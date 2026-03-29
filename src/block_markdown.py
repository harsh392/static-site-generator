from enum import Enum
from inline_markdown import text_to_textnodes

from parentnode import ParentNode
from textnode import text_node_to_html_node, TextNode, TextType


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"



def block_to_block_type(markdown_text):

    lines = [line.strip() for line in  markdown_text.split("\n")]

    if markdown_text.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING

    if lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE

    if lines[0].startswith('>'):
        for i in range(len(lines)):
            if lines[i].startswith(">") == False:
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    
    if lines[0].startswith('- '):
        for i in range(len(lines)):
            if lines[i].startswith("- ") == False:
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST


    if lines[0].startswith('1. '):
        for i in range(len(lines)):
            if lines[i].startswith(f"{i + 1}. ") == False:
                return BlockType.PARAGRAPH
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for text_node in text_nodes:
        html_nodes.append(text_node_to_html_node(text_node))
    
    return html_nodes

def paragraph_to_html_node(block):

    lines = block.split("\n")
    paragraph = " ".join(line.strip() for line in lines)
    children = text_to_children(paragraph)
    return ParentNode("p", children)

def heading_to_html_node(block):
    lines = block.split("\n")
    i = lines[0].count("#")
    lines[0] = lines[0][i + 1:]

    headings = " ".join(lines)
    children = text_to_children(headings)
    return ParentNode(f"h{i}", children)

def code_to_html_node(block):
    code = block[4:-3]
    lines = code.split("\n")
    code = "\n".join(line.strip() for line in lines)
    raw_text_node = TextNode(code, TextType.TEXT)
    child = text_node_to_html_node(raw_text_node)
    code = ParentNode("code", [child])
    return ParentNode(f"pre", [code])


def ulist_to_html_node(block):
    lines = block.split("\n")
    items = []
    for line in lines:
        line = line[2:]
        children = text_to_children(line)
        items.append(ParentNode("li", children))

    return ParentNode("ul", items)


def olist_to_html_node(block):
    lines = block.split("\n")
    items = []
    for line in lines:
        line = line.split('. ')[1]
        children = text_to_children(line)
        items.append(ParentNode("li", children))

    return ParentNode("ol", items)

    
def quote_to_html_node(block):
    lines = block.split("\n")
    items = []
    for line in lines:
        line = line.lstrip('>').strip()
        items.append(line)

    item = " ".join(items)
    children = text_to_children(item)
    return ParentNode("blockquote", children)

    
    

def block_to_html_node(block):
    block_type = block_to_block_type(block)
    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)
    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)
    if block_type == BlockType.CODE:
        return code_to_html_node(block)
    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)
    if block_type == BlockType.UNORDERED_LIST:
        return ulist_to_html_node(block)
    if block_type == BlockType.ORDERED_LIST:
        return olist_to_html_node(block)
    raise ValueError("invalid block type")

def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")

    markdown_blocks = []
    for block in blocks:
        block = block.strip()
        if block != "":
            markdown_blocks.append(block)
    

    return markdown_blocks

    


def markdown_to_html_node(markdown):

    markdown_blocks = markdown_to_blocks(markdown)  
    children = []
    for markdown_block in markdown_blocks:
        html_node = block_to_html_node(markdown_block)
        children.append(html_node)
    
    return ParentNode("div", children)



