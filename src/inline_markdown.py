from textnode import TextType, TextNode




def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes =[]
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
        else:
            parts = old_node.text.split(delimiter)
            if len(parts) % 2 == 0:
                raise Exception(f"Need closing {delimiter}")
            for i in range(len(parts)):
                if i % 2 == 0:
                    even_item = TextNode(parts[i], TextType.TEXT)
                    new_nodes.append(even_item)
                else:
                    odd_item = TextNode(parts[i], text_type)
                    new_nodes.append(odd_item)
    return new_nodes
