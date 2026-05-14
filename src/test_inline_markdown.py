import unittest

from src.textnode import TextNode, TextType
from src.inline_markdown import split_nodes_delimiter, split_nodes_image, split_nodes_link
from src.inline_markdown import extract_markdown_images, extract_markdown_links
from src.inline_markdown import text_to_textnodes, markdown_to_blocks



class Test_split_nodes_delimiter(unittest.TestCase):
    def test_plain_text(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node], "_", TextType.TEXT), [TextNode("This is text with a `code block` word", TextType.TEXT)])

    def test_code_block(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node], "`", TextType.CODE), [
                                                                                TextNode("This is text with a ", TextType.TEXT),
                                                                                TextNode("code block", TextType.CODE),
                                                                                TextNode(" word", TextType.TEXT),
                                                                            ])

    def test_italic_text(self):
        node = TextNode("This is text with an _italic_ word", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node], "_", TextType.ITALIC), [
                                                                                TextNode("This is text with an ", TextType.TEXT),
                                                                                TextNode("italic", TextType.ITALIC),
                                                                                TextNode(" word", TextType.TEXT),
                                                                              ])

    def test_bold_text(self):
        node = TextNode("This is text with a **bold** word", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node], "**", TextType.BOLD), [
                                                                                TextNode("This is text with a ", TextType.TEXT),
                                                                                TextNode("bold", TextType.BOLD),
                                                                                TextNode(" word", TextType.TEXT),
                                                                             ])

    def test_starting_with_bold_delimiter(self):
        node = TextNode("**Bold** word", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node], "**", TextType.BOLD), [
                                                                                TextNode("Bold", TextType.BOLD),
                                                                                TextNode(" word", TextType.TEXT),
                                                                             ])

    def test_italic_text_type(self):
        node = TextNode("_This text is in italic_", TextType.ITALIC)
        self.assertEqual(split_nodes_delimiter([node], "_", TextType.ITALIC), [TextNode("_This text is in italic_", TextType.ITALIC)])

    def test_unclosed_delimiter(self):
        node = TextNode("_This text is unclosed", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "_", TextType.ITALIC)               


class Test_extract_markdown_images_and_links(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with two [links](https://i.imgur.com/zjjcJKZ.png) and [these nuts](https://www.alloveryourface.net)"
        )
        self.assertListEqual([("links", "https://i.imgur.com/zjjcJKZ.png"), ("these nuts", "https://www.alloveryourface.net")], matches)

    def test_extract_markdown_links_in_text_with_img(self):
        matches = extract_markdown_links(
            "This is text with one ![image](https://i.imgur.com/zjjcJKZ.png) and [this link](https://www.alloveryourface.net)"
        )
        self.assertListEqual([("this link", "https://www.alloveryourface.net")], matches)
    def test_extract_markdown_images_no_images(self):
        matches = extract_markdown_images("just text")
        self.assertEqual([], matches)


class Test_split_nodes_images_and_links(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with an [image](https://i.imgur.com/zjjcJKZ.png) and another [second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second image", TextType.LINK, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )     

    def test_split_link_plain_text(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        self.assertEqual(split_nodes_link([node]), [TextNode("This is text with a `code block` word", TextType.TEXT)])

    def test_split_images_no_images(self):
        node = TextNode("just plain text", TextType.TEXT)
        self.assertEqual(split_nodes_image([node]), [node])

    def test_split_links_at_start(self):
        node = TextNode("[boot](https://boot.dev) is great", TextType.TEXT)
        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("boot", TextType.LINK, "https://boot.dev"),
                TextNode(" is great", TextType.TEXT),
            ],
        )   

    def test_split_images_at_end(self):
        node = TextNode("look here ![pic](https://x.com/a.png)", TextType.TEXT)
        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("look here ", TextType.TEXT),
                TextNode("pic", TextType.IMAGE, "https://x.com/a.png"),
            ],
        )

    def test_split_links_multiple_nodes(self):
        nodes = [
            TextNode("go to [a](https://a.com)", TextType.TEXT),
            TextNode("already bold", TextType.BOLD),
        ]
        self.assertEqual(
            split_nodes_link(nodes),
            [
                TextNode("go to ", TextType.TEXT),
                TextNode("a", TextType.LINK, "https://a.com"),
                TextNode("already bold", TextType.BOLD),
            ],
        ) 

    def test_split_image_italic_text_type(self):
        node = TextNode("_This text is in italic_", TextType.ITALIC)
        self.assertEqual(split_nodes_image([node]), [TextNode("_This text is in italic_", TextType.ITALIC)])

    def test_split_image_and_link(self):
        node = TextNode(
            "text [boot](https://boot.dev) and ![img](https://img.com/p.png)",
            TextType.TEXT,
        )
        self.assertEqual(
            split_nodes_image(split_nodes_link([node])), 
            [
                TextNode("text ", TextType.TEXT),
                TextNode("boot", TextType.LINK, "https://boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("img", TextType.IMAGE, "https://img.com/p.png"),
            ]
        )


class Test_text_to_textnodes(unittest.TestCase):
    def test_all_in_one(self):
        nodes = text_to_textnodes("This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)")
        self.assertEqual(nodes, 
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ]
        )


