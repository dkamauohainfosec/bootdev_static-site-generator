import unittest
from htmlnode import LeafNode

class TestLeafNode(unittest.TestCase):
  def test_to_html(self):
    node = LeafNode("p", "Hello, world!")

    self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

  def test_to_html_raises_value_error(self):
    node = LeafNode("a", None)

    with self.assertRaises(ValueError):
      node.to_html()

  def test_leafnode_has_no_children(self):
    node = LeafNode("a", "Google", {"href": "https://www.google.com"})

    self.assertIsNone(node.children)
