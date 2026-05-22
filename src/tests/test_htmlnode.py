import unittest
from src.htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
  def test_props_to_html(self):
    node = HTMLNode(
      props={
        "href": "https://www.google.com",
        "target": "_blank",
      }
    )

    self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')

  def test_props_to_html_none(self):
    node = HTMLNode()

    self.assertEqual(node.props_to_html(), "")

  def test_props_to_html_single_prop(self):
    node = HTMLNode(props={"class": "main-heading"})

    self.assertEqual(node.props_to_html(), ' class="main-heading"')\
    

if __name__ == "__main__":
  unittest.main()