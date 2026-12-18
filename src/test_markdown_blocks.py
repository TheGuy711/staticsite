import unittest

from markdown_blocks import (
    BlockType,
    block_to_block_type,
    markdown_to_blocks,
    markdown_to_html_node,
)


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


class TestBlockToBlockType(unittest.TestCase):
    def test_headings(self):
        self.assertEqual(block_to_block_type("# heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("####### too many"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("#nospace"), BlockType.PARAGRAPH)

    def test_code(self):
        self.assertEqual(block_to_block_type("```\ncode\n```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("```\nnot closed"), BlockType.PARAGRAPH)

    def test_quote(self):
        self.assertEqual(block_to_block_type("> quote\n> more"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type(">no space ok"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("> quote\nnot"), BlockType.PARAGRAPH)

    def test_unordered_list(self):
        self.assertEqual(block_to_block_type("- a\n- b"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("- a\nb"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("-a"), BlockType.PARAGRAPH)

    def test_ordered_list(self):
        self.assertEqual(
            block_to_block_type("1. a\n2. b\n3. c"), BlockType.ORDERED_LIST
        )
        self.assertEqual(block_to_block_type("1. a\n3. b"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("2. a"), BlockType.PARAGRAPH)

    def test_paragraph(self):
        self.assertEqual(block_to_block_type("just text"), BlockType.PARAGRAPH)


class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        md = "# Title\n\n### Sub **bold**"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><h1>Title</h1><h3>Sub <b>bold</b></h3></div>",
        )

    def test_quote(self):
        md = "> This is a\n> quote _here_"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><blockquote>This is a quote <i>here</i></blockquote></div>",
        )

    def test_lists(self):
        md = "- one\n- **two**\n\n1. first\n2. second"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ul><li>one</li><li><b>two</b></li></ul><ol><li>first</li><li>second</li></ol></div>",
        )

    def test_link_and_image(self):
        md = "A [link](https://boot.dev) and ![img](https://a.com/i.png)"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            '<div><p>A <a href="https://boot.dev">link</a> and <img src="https://a.com/i.png" alt="img"></img></p></div>',
        )


if __name__ == "__main__":
    unittest.main()
