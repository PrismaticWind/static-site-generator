import unittest

from src.textnode import TextNode, TextType, text_node_to_html_node



class Test_Text_node_to_HTML_node(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_link_bold(self):
        node = TextNode("E' un pollo!", TextType.BOLD, "www.èunpollo.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "E' un pollo!")

    def test_img(self):
        node = TextNode("Voglio morireee", TextType.IMAGE, "www.dioubriaconudo.it")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "www.dioubriaconudo.it", "alt": "Voglio morireee"})

    def test_invalid_text_type(self):
        with self.assertRaises(ValueError):
            text_node_to_html_node(TextNode("Aiuto", "HELP"))