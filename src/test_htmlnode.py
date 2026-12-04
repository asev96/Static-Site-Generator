from htmlnode import HTMLNode, LeafNode, ParentNode
import unittest

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(props={"href":"https://example.com"})
        node2 = HTMLNode(props={})
        node3 = HTMLNode(props={"href":"https://example.com", "target": "__blank"})
        self.assertEqual(node.props_to_html(), ' href="https://example.com"')
        self.assertEqual(node2.props_to_html(), "")
        self.assertEqual(node3.props_to_html(), ' href="https://example.com" target="__blank"')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "hello, world!")
        self.assertEqual(node.to_html(), "<p>hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "click", {"href": "https://www.example.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.example.com">click</a>')

    def test_to_html_with_children(self):
       child_node = LeafNode("span", "child")
       parent_node = ParentNode("div", [child_node])
       self.assertEqual(parent_node.to_html(),"<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )


    def test_to_html_with_emptychildren(self):
        parent_node = ParentNode("div", [])
        self.assertEqual(parent_node.to_html(), "<div></div>")
