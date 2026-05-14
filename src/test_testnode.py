import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)


    def test_1(self):
        node = TextNode("This is a text node", TextType.BOLD, None)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_2(self):
        node = TextNode("This", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_3(self):
        node = TextNode(69, TextType.BOLD)
        node2 = TextNode("69", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_4(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_different_url(self):
        node = TextNode("text", TextType.LINK, "https://a.com")
        node2 = TextNode("text", TextType.LINK, "https://b.com")
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()