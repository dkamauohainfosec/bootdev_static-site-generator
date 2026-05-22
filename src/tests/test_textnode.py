import unittest
from src.textnode import TextNode, TextType, text_node_to_html_node

class TestTextNode(unittest.TestCase):
    ### Test cases for TextNode ###
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq_text(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Hi", TextType.BOLD)

        self.assertNotEqual(node, node2)
    
    def test_url(self):
        node = TextNode("google.com", TextType.LINK, "https://google.com")
        node2 = TextNode("google.com", TextType.LINK, "https://google.com")

        self.assertEqual(node, node2)
    
    ### Test Cases for text_node_to_html_node() ###
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)

        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is bold text", TextType.BOLD)

        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is bold text")

    def test_italic(self):
        node = TextNode("This is italic text", TextType.ITALIC)

        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is italic text")

    def test_code(self):
        node = TextNode("This is a code block", TextType.CODE)

        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code block")

    def test_link(self):
        node = TextNode("Boot.dev", TextType.LINK, "https://boot.dev")

        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Boot.dev")
        self.assertEqual(html_node.props, {"href": "https://boot.dev"})

    def test_image(self):
        node = TextNode("shrek.png", TextType.IMAGE, "https://www.pinterest.com/pin/shrek-png--774124930254926/")

        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "https://www.pinterest.com/pin/shrek-png--774124930254926/", "alt": "shrek.png"})

    def test_invalid_text_type(self):
        node = TextNode("Sample text", "sample")

        with self.assertRaises(ValueError):
            text_node_to_html_node(node)

    

if __name__ == "__main__":
    unittest.main()