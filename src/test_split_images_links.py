import unittest
from split_images_links import split_nodes_image, split_nodes_link
from textnode import TextType, TextNode


class TestSplitNode(unittest.TestCase):

    def test_split_links_no_links(self):
        node = TextNode("this some text", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual([node], new_nodes)

    def test_split_links_starts_with_link(self):
        node = TextNode("[google.com](https://google.com) is a search engine", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("google.com", TextType.LINKS, "https://google.com"),
                TextNode(" is a search engine", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_non_text_node(self):
        node = TextNode("already bold", TextType.BOLD)
        new_nodes = split_nodes_image([node])
        self.assertListEqual([node], new_nodes)

    def test_split_link_ends_with_link(self):
        node = TextNode("a search engine is [google.com](https://google.com)", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("a search engine is ", TextType.TEXT),
                TextNode("google.com", TextType.LINKS, "https://google.com"),

            ],
            new_nodes
        )
