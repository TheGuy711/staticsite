import unittest

from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_with_url(self):
        node = TextNode("link", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("link", TextType.LINK, "https://www.boot.dev")
        self.assertEqual(node, node2)

    def test_not_eq_text_type(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_not_eq_text(self):
        node = TextNode("one", TextType.TEXT)
        node2 = TextNode("two", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_not_eq_url(self):
        node = TextNode("link", TextType.LINK, None)
        node2 = TextNode("link", TextType.LINK, "https://www.boot.dev")
        self.assertNotEqual(node, node2)

    def test_url_defaults_to_none(self):
        node = TextNode("plain", TextType.TEXT)
        self.assertIsNone(node.url)

    def test_repr(self):
        node = TextNode("anchor", TextType.LINK, "https://www.boot.dev")
        self.assertEqual(repr(node), "TextNode(anchor, link, https://www.boot.dev)")


class TestTextNodeToHTMLNode(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        html_node = text_node_to_html_node(TextNode("bold", TextType.BOLD))
        self.assertEqual(html_node.to_html(), "<b>bold</b>")

    def test_italic(self):
        html_node = text_node_to_html_node(TextNode("it", TextType.ITALIC))
        self.assertEqual(html_node.to_html(), "<i>it</i>")

    def test_code(self):
        html_node = text_node_to_html_node(TextNode("x = 1", TextType.CODE))
        self.assertEqual(html_node.to_html(), "<code>x = 1</code>")

    def test_link(self):
        node = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(
            html_node.to_html(), '<a href="https://www.boot.dev">Boot.dev</a>'
        )

    def test_image(self):
        node = TextNode("a cat", TextType.IMAGE, "https://example.com/cat.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {"src": "https://example.com/cat.png", "alt": "a cat"},
        )

    def test_invalid_type(self):
        node = TextNode("bad", "not-a-type")
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)


if __name__ == "__main__":
    unittest.main()
