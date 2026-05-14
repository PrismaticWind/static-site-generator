import unittest

from src.htmlnode import HTMLNode, ParentNode, LeafNode

class TestHTMLNode(unittest.TestCase):
    def test_greeting(self):
        node = HTMLNode(props={"class":"greeting"})
        self.assertEqual(node.props_to_html(), ' class="greeting"')

    def test_three_props(self):
        node = HTMLNode(props={"these":"nuts", "all":"over", "your":"face"})
        self.assertEqual(node.props_to_html(), f' these="nuts" all="over" your="face"')

    def test_repr(self):
        node = HTMLNode(tag="404", value="brain", children="not", props={"found":"."})
        self.assertEqual(node.__repr__(), "tag=404, value=brain, children=not, props={'found': '.'}")


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    
    def test_to_html_with_multiple_parents(self):
        node = ParentNode(
            "p",
            [
                ParentNode("b", []),
                ParentNode("p", []),
                ParentNode("i", []),
                ParentNode("a", []),
            ],
        )

        self.assertEqual(node.to_html(), "<p><b></b><p></p><i></i><a></a></p>")

    def test_nested_multiple_parents(self):
        node = ParentNode(
            "p",
            [
                ParentNode(
                    "b", 
                [
                    ParentNode("b", []),
                    ParentNode("p", []),
                    ParentNode("i", []),
                    ParentNode("a", []),
                ]
                ),
                ParentNode("p", []),
                ParentNode("i", []),
                ParentNode("a", []),
            ],
        )

        self.assertEqual(node.to_html(), "<p><b><b></b><p></p><i></i><a></a></b><p></p><i></i><a></a></p>")

    def test_nested_multiple_parents_and_children(self):
        node = ParentNode(
            "p",
            [
                ParentNode(
                    "b", 
                    [
                    ParentNode(
                        "b", 
                        [
                            LeafNode("b", "Bold text"),
                            LeafNode(None, "Normal text"),
                            LeafNode("i", "italic text"),
                            LeafNode(None, "Normal text"),
                        ]
                    ),
                        ParentNode("p", []),
                        ParentNode("i", []),
                        ParentNode("a", []),
                    ]
                ),
                ParentNode("p", []),
                ParentNode("i", []),
                ParentNode("a", []),
            ],
        )

        self.assertEqual(node.to_html(), "<p><b><b><b>Bold text</b>Normal text<i>italic text</i>Normal text</b><p></p><i></i><a></a></b><p></p><i></i><a></a></p>")

    def test_multiple_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )

        self.assertEqual(node.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")

    def test_no_tag_raises(self):
        with self.assertRaises(ValueError):
            ParentNode(None, []).to_html()

    def test_no_children_raises(self):
        with self.assertRaises(ValueError):
            ParentNode("div", None).to_html()

class TestLeafNode(unittest.TestCase):
    def test_to_html(self):
        node = LeafNode("a", "Slap me!", {"href": "https://www.goggle.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.goggle.com">Slap me!</a>')

    def test_tag_None(self):
        node = LeafNode(None, "Hello world")
        self.assertEqual(node.to_html(), "Hello world")

    def test_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_repr(self):
        node = LeafNode(tag="404", value="brain", props={"not":"found"})
        self.assertEqual(node.__repr__(), "tag=404, value=brain, props={'not': 'found'}")