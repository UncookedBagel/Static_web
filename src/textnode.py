from enum import Enum
from htmlnode import *

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"

class TextNode():
    def __init__(self,text,TextType, url=None):
        self.text = text
        self.text_type = TextType
        self.url = url
    
    def __eq__(self,other):
        return (
            self.text == other.text
            and self.text_type == other.text_type
            and self.url == other.url
        )
    
    def __repr__(self):
        text_node = f"TextNode({self.text}, {self.text_type.value}, {self.url})"
        return text_node

def text_node_to_html_node(text_node):
    match text_node.text_type:
        case TextType.TEXT:
            plain_node = LeafNode(None, text_node.text)
            return plain_node
        case TextType.BOLD:
            bold_node = LeafNode("b",text_node.text)
            return bold_node
        case TextType.ITALIC:
            italic_node = LeafNode("i",text_node.text)
            return italic_node
        case TextType.CODE:
            code_node = LeafNode("code",text_node.text)
            return code_node
        case TextType.LINK:
            link_node = LeafNode("a",text_node.text, {"href": text_node.url})
            return link_node
        case TextType.IMAGE:
            image_node = LeafNode("img","",{"src":text_node.url, "alt": text_node.text})
            return image_node
        case _:
            raise Exception("Invalid format")
        
        