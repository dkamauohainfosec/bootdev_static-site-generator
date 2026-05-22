from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes, delimiter, text_type):
  new_nodes = []
  for old_node in old_nodes:
    if old_node.text_type != TextType.TEXT:
      new_nodes.append(old_node)
      continue

    split_text = old_node.text.split(delimiter)

    if len(split_text) % 2 == 0:
      raise ValueError("invalid markdown syntax")
    
    for i in range(len(split_text)):
      section = split_text[i]

      if section == "":
        continue
      if i % 2 == 0:
        new_nodes.append(TextNode(section, TextType.TEXT))
      else:
        new_nodes.append(TextNode(section, text_type))
  return new_nodes

def split_nodes_image(old_nodes):
  return

def split_nodes_link(old_nodes):
  return
