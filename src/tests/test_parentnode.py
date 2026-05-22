import unittest
from htmlnode import LeafNode, ParentNode

class TestParentNode(unittest.TestCase):
  def test_to_html_with_children(self):
    child_node = LeafNode("span", "child")
    parent_node = ParentNode("div", [child_node])

    self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

  def test_to_html_with_grandchildren(self):
    grandchild_node = LeafNode("i", "italic text")
    child_node = ParentNode("span", [grandchild_node])
    parent_node = ParentNode("div", [child_node])

    self.assertEqual(parent_node.to_html(), "<div><span><i>italic text</i></span></div>")
  
  def test_no_tag(self):
    child_node = LeafNode("p", "child")
    parent_node = ParentNode(None, [child_node])

    with self.assertRaises(ValueError) as context:
      parent_node.to_html()
    
    self.assertEqual(str(context.exception), "All parent nodes must have a tag")

  def test_no_children(self):
    parent_node = ParentNode("div", None)

    with self.assertRaises(ValueError) as context:
      parent_node.to_html()

    self.assertEqual(str(context.exception), "All parent nodes must contain children")