import unittest
from blocktype import BlockType, block_to_block_type


class TestMakrdownToHTML(unittest.TestCase):
    def test_block_to_block_type(self):
        block = "# heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

        block = "```\ncode\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

        block = ">quote\n>quote\n>quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

        block = "- item 1\n- item 2\n- item 3"
        self.assertEqual(block_to_block_type(block),BlockType.UNORDERED_LIST)

        block = "1. first\n2. second\n3. third"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

        block = "paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)
