from htmlnode import *
from textnode import *
from blocks import *
import pathlib
import re
import os
import shutil
os.name

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    new_node = None
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        parts = node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise Exception("No closing delimiter found")
        for i in range(0,len(parts)):
            if parts[i] == "":
                    continue
            if i % 2 == 0:
                new_node = TextNode(parts[i],TextType.TEXT)
            elif i % 2 == 1:
                
                new_node = TextNode(parts[i],text_type)
            
            new_nodes.append(new_node)
    return new_nodes

def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)",text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)",text)
    return matches

def split_nodes_image(old_nodes):
    new_node = []
    for node in old_nodes:
        images = extract_markdown_images(node.text)
        remaining_text = node.text
        if len(images) == 0:
            new_node.append(node)
            continue
        for image in images:
            sections = remaining_text.split(f"![{image[0]}]({image[1]})", 1)
            if sections[0] != "":
                new_node.append(TextNode(sections[0],TextType.TEXT))
            new_node.append(TextNode(image[0],TextType.IMAGE,image[1]))
            remaining_text = sections[1]
        if remaining_text != "":
            new_node.append(TextNode(remaining_text,TextType.TEXT))
    return new_node
        
    

def split_nodes_link(old_nodes):
    new_node = []
    for node in old_nodes:
        links = extract_markdown_links(node.text)
        remaining_text = node.text
        if len(links) == 0:
            new_node.append(node)
            continue
        for link in links:
            sections = remaining_text.split(f"[{link[0]}]({link[1]})", 1)
            if sections[0] != "":
                new_node.append(TextNode(sections[0],TextType.TEXT))
            new_node.append(TextNode(link[0],TextType.LINK,link[1]))
            remaining_text = sections[1]
        if remaining_text != "":
            new_node.append(TextNode(remaining_text,TextType.TEXT))
    return new_node
    
def text_to_textnodes(text):
    new_node = TextNode(text, TextType.TEXT)
    bold = split_nodes_delimiter([new_node],"**", TextType.BOLD)
    italic = split_nodes_delimiter(bold,"_",TextType.ITALIC)
    code = split_nodes_delimiter(italic,"`",TextType.CODE)
    image = split_nodes_image(code)
    link = split_nodes_link(image)
    
    return link

def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    new_blocks = []
    for block in blocks:
        if block == "":
            continue
        new_blocks.append(block.strip())

    return new_blocks

def markdown_to_html_node(markdown):
    new_blocks = markdown_to_blocks(markdown)
    final = []
    for block in new_blocks:
        new_block = block_to_block_type(block)
        if new_block == BlockType.HEADING:
            heading = (len(block) - len(block.lstrip("#")))
            html_block = ParentNode(f"h{heading}", text_to_children(block.lstrip("#").strip()))
            final.append(html_block)

        if new_block == BlockType.CODE:
            lines = block.split("\n")
            code_text = "\n".join(lines[1:-1]) + "\n"

            code_node = TextNode(code_text, TextType.CODE)
            html_code = text_node_to_html_node(code_node)            
            html_block = ParentNode("pre", [html_code])            
            final.append(html_block)

        if new_block == BlockType.QUOTE:
            new_lines = []
            lines = block.split("\n")
            for line in lines:
                new_lines.append(line[1:].strip())
            html_block = ParentNode('blockquote', text_to_children("\n".join(new_lines)))
            final.append(html_block)
        
        if new_block == BlockType.UNORDERED:
            unord = []
            lines = block.split("\n")
            for line in lines:               
                unord_node = ParentNode('li', text_to_children(line[2:]))
                unord.append(unord_node)
            html_block = ParentNode('ul', unord)
            final.append(html_block)

        if new_block == BlockType.ORDERED:
            ord = []
            lines = block.split("\n")
            for line in lines:
                i = line.find('.')               
                ord_node = ParentNode('li', text_to_children(line[i+2:]))
                ord.append(ord_node)
            html_block = ParentNode('ol', ord)
            final.append(html_block)
        
        if new_block == BlockType.PARAGRAPH:
            para_block = block.replace("\n", " ")
            html_block = ParentNode('p',text_to_children(para_block))
            final.append(html_block)
    html_final = ParentNode('div',final)
    return html_final

def text_to_children(text):
    nodes = []
    processed = text_to_textnodes(text)
    for process in processed:
        nodes.append(text_node_to_html_node(process))          
    return nodes

def copy_all():
    src = "static"
    dst = "docs"

    if os.path.exists(src):
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
    else:
        print("no source")

def extract_title(markdown):
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        if block.startswith("# "):
            return block[2:].strip()
    raise Exception("No h1 header found")
    
def generate_page(from_path, template_path, dest_path,basepath):
    print(f"Generating a page from {from_path} to {dest_path} using {template_path}")
    dir_path = os.path.dirname(dest_path)
    if dir_path:
        os.makedirs(dir_path,exist_ok=True)
    with open(from_path) as f:
        md = f.read()
    with open(template_path) as f:
        template = f.read() 
    html_md = markdown_to_html_node(md).to_html()
    template = template.replace("{{ Title }}",extract_title(md))
    template = template.replace("{{ Content }}", html_md)
    template = template.replace('href="/"', f'href="{basepath}/')
    template = template.replace('src="/"', f'src="{basepath}/')
    with open(dest_path,"w") as f:
        f.write(template)

def generate_pages_recursively(dir_path_content,template_path,dest_dir_path,basepath):
    dirs = os.listdir(dir_path_content)
    
    for dir in dirs:
        
        full_path = os.path.join(dir_path_content,dir)
        isFile = os.path.isfile(full_path)
        if isFile and full_path.endswith(".md"):
           relative = os.path.relpath(full_path,"content")
           relative = relative.replace(".md",".html")
           final_path = os.path.join(dest_dir_path,relative)
           print(final_path)
           generate_page(full_path,template_path,final_path,basepath)
        elif os.path.isdir(full_path):
            
            generate_pages_recursively(full_path,template_path,dest_dir_path,basepath)
