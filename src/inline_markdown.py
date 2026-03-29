from textnode import TextNode, TextType
import re
def split_nodes_delimiter(old_nodes, delimiter, text_type):
    
    textnode_list = []
    for old_node in old_nodes:
        old_node_texttype = old_node.text_type

        if old_node_texttype != TextType.TEXT:
            textnode_list.append(old_node)
            continue
        

        old_node_text = old_node.text

        old_node_split = old_node_text.split(delimiter)

        if len(old_node_split) % 2 == 0:
            raise Exception("Unclosed delimiter")

        for i, split_text in enumerate(old_node_split):

            if split_text == "":
                continue

            node = None
            if i % 2 == 0:
                node = TextNode(split_text, old_node_texttype)
            else:
                node = TextNode(split_text, text_type)
        
            textnode_list.append(node)
    
    return textnode_list


def extract_markdown_images(text):
    regex_pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(regex_pattern, text)
    return matches


def extract_markdown_links(text):
    regex_pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(regex_pattern, text)
    return matches


def split_nodes_image(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        # 1. If it's not a TEXT node, just keep it as-is
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        # 2. Extract all images from the node's text
        matches = extract_markdown_images(old_node.text)
        # 3. If no images, keep the node as-is
        if len(matches) == 0:
            new_nodes.append(old_node)
            continue
        # 4. Loop over each image tuple (alt, url):
        remaining = old_node.text

        for (alt, url) in matches:
            split_text = remaining.split(f"![{alt}]({url})", maxsplit = 1)
            before = split_text[0]
            if before != "":
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(alt,TextType.IMAGE,url))
            remaining = split_text[1]


        if remaining != "":
            new_nodes.append(TextNode(remaining,TextType.TEXT))

        # 5. After the loop, if there's leftover text, append it
    return new_nodes    


def split_nodes_link(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        # 1. If it's not a TEXT node, just keep it as-is
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        # 2. Extract all images from the node's text
        matches = extract_markdown_links(old_node.text)
        # 3. If no images, keep the node as-is
        if len(matches) == 0:
            new_nodes.append(old_node)
            continue
        # 4. Loop over each image tuple (alt, url):
        remaining = old_node.text

        for (alt, url) in matches:
            split_text = remaining.split(f"[{alt}]({url})", maxsplit = 1)
            before = split_text[0]
            if before != "":
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(alt,TextType.LINK,url))
            remaining = split_text[1]


        if remaining != "":
            new_nodes.append(TextNode(remaining,TextType.TEXT))

        # 5. After the loop, if there's leftover text, append it
    return new_nodes    



def text_to_textnodes(text):

    nodes = [TextNode(text, TextType.TEXT)]

    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)


    return nodes

   