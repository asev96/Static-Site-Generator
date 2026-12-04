from textnode import TextNode, TextType
from extract_markdown_images import extract_markdown_images, extract_markdown_links



def  split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
        else:
            markdown_img = extract_markdown_images(old_node.text)
            remaining_text = old_node.text
            for alt, url in markdown_img:
                sections = remaining_text.split(f"![{alt}]({url})", 1)
                if sections[0] != "":

                    new_nodes.append(TextNode(sections[0], TextType.TEXT))
                new_nodes.append(TextNode(alt,  TextType.IMAGES, url))

                remaining_text = sections[1]

            if remaining_text != "":
                new_nodes.append(TextNode(remaining_text, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
   new_nodes = []
   for old_node in old_nodes:
       if old_node.text_type != TextType.TEXT:
           new_nodes.append(old_node)
       else:
           markdown_lnk = extract_markdown_links(old_node.text)
           remaining_text = old_node.text
           for anchor, url in markdown_lnk:
               sections = remaining_text.split(f"[{anchor}]({url})", 1)
               if sections[0]!= "":
                   new_nodes.append(TextNode(sections[0], TextType.TEXT))
               new_nodes.append(TextNode(anchor, TextType.LINKS, url))

               remaining_text = sections[1]
           if remaining_text != "":
               new_nodes.append(TextNode(remaining_text, TextType.TEXT))
   return new_nodes
