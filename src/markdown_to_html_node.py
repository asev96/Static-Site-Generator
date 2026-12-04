from blocktype import block_to_block_type
from markdown_to_blocks import markdown_to_blocks
from text_to_textnodes import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType
from htmlnode import HTMLNode, ParentNode
from blocktype import BlockType


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    block_list = []

    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            block_list.append(paragraph_to_html_node(block))
        elif block_type == BlockType.HEADING:
            block_list.append(heading_to_html_node(block))
        elif block_type == BlockType.CODE:
            block_list.append(code_to_html_node(block))
        elif block_type == BlockType.QUOTE:
            block_list.append(quote_to_html_node(block))
        elif block_type == BlockType.UNORDERED_LIST:
            block_list.append(ulist_to_html_node(block))
        elif block_type == BlockType.ORDERED_LIST:
            block_list.append(olist_to_html_node(block))





    return ParentNode("div", block_list, None)






def text_to_children(text):
    text_node_list = text_to_textnodes(text)
    html_node_list = []
    for text_node in text_node_list:
        html_node = text_node_to_html_node(text_node)
        html_node_list.append(html_node)
    return html_node_list

def paragraph_to_html_node(block):
    parts = block.split("\n")
    text = " ".join(parts)
    children = text_to_children(text)
    return ParentNode("p", children, None)

def heading_to_html_node(block):
    level = 0
    for char in block:
        if char =="#":
            level += 1
        if char != "#":
            break
    tag = f"h{level}"
    text = block[level + 1:]
    children = text_to_children(text)
    return ParentNode(tag, children, None)


def code_to_html_node(block):
    text = block[4: -3]
    code_textnode = TextNode(text, TextType.CODE)
    code_node = text_node_to_html_node(code_textnode)
    return ParentNode("pre", [code_node], None)

def quote_to_html_node(block):
    lines = block.split("\n")
    cleaned = []
    for line in lines:
        stripped_line = line.lstrip(">")
        cleaned.append(stripped_line.strip())

    text = " ".join(cleaned)
    children = text_to_children(text)
    return ParentNode("blockquote", children, None)

def ulist_to_html_node(block):
    lines = block.split("\n")
    items = []
    for line in lines:
        sliced_line = line[2:]
        children = text_to_children(sliced_line)
        parent = ParentNode("li", children, None)
        items.append(parent)
    return ParentNode("ul", items, None)

def olist_to_html_node(block):
    lines = block.split("\n")
    items = []
    for line in lines:
        split_line = line.split(". ", 1)
        children = text_to_children(split_line[1])
        parent = ParentNode("li", children, None)
        items.append(parent)
    return ParentNode("ol", items, None)
