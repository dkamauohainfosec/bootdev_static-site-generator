import unittest

from helpers.split_delimiter import split_nodes_delimiter
from textnode import TextNode, TextType

class TestSplitDelimiter(unittest.TestCase):
  def test_split_code(self):
    node = TextNode("This is text with a `code block` in it", TextType.TEXT)
    new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)

    self.assertEqual(new_nodes, [
      TextNode("This is text with a ", TextType.TEXT),
      TextNode("code block", TextType.CODE),
      TextNode(" in it", TextType.TEXT)
    ])

  def test_does_not_split_bold(self):
    node = TextNode("already bold", TextType.BOLD)
    new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)

    self.assertEqual(new_nodes, [node])

  def test_unmatched_delimiter(self):
    node = TextNode("This has an `unclosed code block", TextType.TEXT)

    with self.assertRaises(ValueError):
      split_nodes_delimiter([node], "`", TextType.CODE)