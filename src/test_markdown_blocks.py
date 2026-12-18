import unittest

from markdown_blocks import markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_newlines(self):
        md = """
This is **bolded** paragraph




This is another paragraph
"""
        self.assertEqual(
            markdown_to_blocks(md),
            ["This is **bolded** paragraph", "This is another paragraph"],
        )

    def test_markdown_to_blocks_heading(self):
        md = "# Heading\n\nParagraph text\n\n- item 1\n- item 2"
        self.assertEqual(
            markdown_to_blocks(md),
            ["# Heading", "Paragraph text", "- item 1\n- item 2"],
        )

    def test_empty(self):
        self.assertEqual(markdown_to_blocks("\n\n\n"), [])


if __name__ == "__main__":
    unittest.main()
