import unittest
from extract_markdown_images import extract_markdown_images, extract_markdown_links

class TestMarkdownImg(unittest.TestCase):

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is a test with an ![image](https://i.imgur.com/zjjcJKZ.png)"

        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is a test with an [link](https://link.url)"

        )
        self.assertListEqual([("link", "https://link.url")], matches)

    def test_extract_markdown_images_multiple(self):
            text = "Here is ![one](https://i.imgur.com/1.png) and ![two](https://i.imgur.com/2.png)"
            matches = extract_markdown_images(text)
            self.assertListEqual(
                [("one", "https://i.imgur.com/1.png"), ("two", "https://i.imgur.com/2.png")],
                matches,
            )

    def test_extract_markdown_links_ignores_images(self):
            text = "Here is an ![image](https://i.imgur.com/1.png) and a [link](https://boot.dev)"
            matches = extract_markdown_links(text)
            self.assertListEqual([("link", "https://boot.dev")], matches)

    def test_extract_no_matches(self):
            self.assertListEqual([], extract_markdown_images("Plain text without images."))
            self.assertListEqual([], extract_markdown_links("Plain text without links."))
