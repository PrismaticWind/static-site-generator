from enum import Enum

from htmlnode import ParentNode
from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node

class BlockType(Enum):
    HEADING = "heading"
    PARAGRAPH = "paragraph"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"


def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    treated_blocks = []
    for block in blocks:
        stripped = block.strip()
        if stripped:
            treated_blocks.append(stripped)
    return treated_blocks


def block_to_block_type(block):
    if block.startswith("#"):
        count = get_heading_level(block)
        if 1 <= count < 7 and len(block) > count and block[count] == " ":
            return BlockType.HEADING
    
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    
    if block.startswith(">"):
        is_quote = True
        lines = block.split("\n")
        for line in lines:
            if line.startswith(">"):
                continue
            else:
                is_quote = False
                break 
        if is_quote:
            return BlockType.QUOTE

    if block.startswith("- "):
        is_unordered_list = True
        lines = block.split("\n")
        for line in lines:
            if line.startswith("- "):
                continue
            else:
                is_unordered_list = False
                break
        if is_unordered_list:
            return BlockType.UNORDERED_LIST

    list_n = 1
    if block.startswith("1. "):
        is_ordered = True
        lines = block.split("\n")
        for line in lines:
            if line.startswith(f"{list_n}. "):
                list_n += 1
                continue
            else:
                is_ordered = False
                break
        if is_ordered:
            return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown):
    html_nodes = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        html_nodes.append(blocktype_to_html_node(block))
    return ParentNode("div", html_nodes)


def blocktype_to_html_node(block):
    blocktype = block_to_block_type(block)

    if blocktype == BlockType.HEADING:
        count = get_heading_level(block)
        text = block[count + 1:]
        children = text_to_children(text)
        return ParentNode(f"h{count}", children)

    if blocktype == BlockType.PARAGRAPH:
        text = block.replace("\n", " ")
        children = text_to_children(text)
        return ParentNode("p", children)

    if blocktype == BlockType.CODE:
        text = block[4:-3]
        code_text_node = TextNode(text, TextType.TEXT)
        code_html_node = text_node_to_html_node(code_text_node)
        return ParentNode("pre", [ParentNode("code", [code_html_node])])

    if blocktype == BlockType.QUOTE:
        text = parse_quote_block(block)
        children = text_to_children(text)
        return ParentNode("blockquote", children)

    if blocktype == BlockType.UNORDERED_LIST:
        li_nodes = parse_ul_block(block)
        return ParentNode("ul", li_nodes)

    if blocktype == BlockType.ORDERED_LIST:
        li_nodes = parse_ol_block(block)
        return ParentNode("ol", li_nodes)

    raise ValueError(f"invalid block type: {blocktype}")


def text_to_children(text):
    children = []
    text_nodes = text_to_textnodes(text)
    for node in text_nodes:
        children.append(text_node_to_html_node(node))
    return children


def get_heading_level(block):
    count = 0
    for char in block:
        if char == "#":
            count += 1
        else:
            break
    return count


def parse_quote_block(block):
    cleaned_lines = []
    lines = block.split("\n")
    for line in lines:
        if not line.startswith(">"):
            raise ValueError("invalid quote block")
        cleaned_lines.append(line[1:].strip())
    return " ".join(cleaned_lines)    


def parse_ul_block(block):
    li_nodes = []
    lines = block.split("\n")
    for line in lines:
        if not line.startswith("- "):
            raise ValueError("invalid unordered list block")
        text = line[2:]
        children = text_to_children(text)
        li_nodes.append(ParentNode("li", children))
    return li_nodes


def parse_ol_block(block):
    li_nodes = []
    lines = block.split("\n")
    for i, line in enumerate(lines):
        expected_prefix = f"{i + 1}. "
        if not line.startswith(expected_prefix):
            raise ValueError("invalid ordered list block")
        text = line[len(expected_prefix):]
        children = text_to_children(text)
        li_nodes.append(ParentNode("li", children))
    return li_nodes