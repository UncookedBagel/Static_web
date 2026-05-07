import unittest
from blocks import BlockType,block_to_block_type

class TestBlocks(unittest.TestCase):
    def test_heading(self):
        md = "# Hello world!"
        self.assertEqual(block_to_block_type(md), BlockType.HEADING)
    def test_heading2(self):
        md = "## Hello world!"
        self.assertEqual(block_to_block_type(md), BlockType.HEADING)
    def test_heading3(self):
        md = "### Hello world!"
        self.assertEqual(block_to_block_type(md), BlockType.HEADING)
    def test_heading4(self):
        md = "#### Hello world!"
        self.assertEqual(block_to_block_type(md), BlockType.HEADING)
    def test_heading5(self):
        md = "##### Hello world!"
        self.assertEqual(block_to_block_type(md), BlockType.HEADING)
    def test_heading6(self):
        md = "###### Hello world!"
        self.assertEqual(block_to_block_type(md), BlockType.HEADING)
        
    def test_code(self):
        md = "```\n Hello World\n```"
        self.assertEqual(block_to_block_type(md), BlockType.CODE)
    
    def test_quote(self):
        md = ">Hello world!"
        self.assertEqual(block_to_block_type(md), BlockType.QUOTE)
    
    def test_unordered(self):
        md = "- hello world"
        self.assertEqual(block_to_block_type(md), BlockType.UNORDERED)
    
    def test_ordered(self):
        md = "1. hello World\n2. goodbye"
        self.assertEqual(block_to_block_type(md), BlockType.ORDERED)

    def test_paragraph(self):
        md = "Hello World!"
        self.assertEqual(block_to_block_type(md), BlockType.PARAGRAPH)
    
    def test_quote_multiline(self):
        md = ">line one\n>line two"
        self.assertEqual(block_to_block_type(md), BlockType.QUOTE)

    def test_unordered_multiline(self):
        md = "- item one\n- item two"
        self.assertEqual(block_to_block_type(md), BlockType.UNORDERED)






if __name__ == "__main__":
    unittest.main()