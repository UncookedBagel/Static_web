class HTMLNode():
    def __init__(self,tag = None, value = None, children = None, props = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def to_html(self):
        raise NotImplementedError("to_html method not implemented")
    
    def props_to_html(self):
        string = ""
        if self.props == None or self.props == {}:
            return ""
        if self.props:
            for k,v in self.props.items():
                string += f' {k}="{v}"'
        return string
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
    
class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, props)
        self.tag = tag
        self.value = value
        self.props = props

    def to_html(self):
        if self.value == None:
            raise ValueError("No value found")
        if self.tag == None:
            return f"{self.value}"
        return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'
    
    def __repr__(self):
        leaf_node = f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'
        return leaf_node

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props = None):
        super().__init__(tag, children)
        self.tag = tag
        self.children = children
        self.props = props
    
    def to_html(self):
        result = ""
        if self.tag == None:
            raise ValueError("No tag found")
        if self.children == None:
            raise ValueError("No children found")
        for child in self.children:
            result += child.to_html()
        return f'<{self.tag}>{result}</{self.tag}>'
            
            