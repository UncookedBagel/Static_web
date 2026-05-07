from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED = "unordered list"
    ORDERED = "ordered list"

def block_to_block_type(block):
    lines = block.split("\n")
    
   
    if block.startswith(('# ','## ','### ','#### ','##### ','###### ')):        
        return BlockType.HEADING
    
    if lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE
    
    if block.startswith((">","> ")):
        for line in lines:
            if not line.startswith((">","> ")):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED
    
    if block.startswith("1. "):
        n = 1
        for line in lines:
            if not line.startswith(f"{n}. "):
                return BlockType.PARAGRAPH
            n += 1      
        return BlockType.ORDERED
    
    return BlockType.PARAGRAPH


