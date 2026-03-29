from htmlnode import HTMLNode

class ParentNode(HTMLNode):

    def __init__(self, tag, children, props = None):

        super().__init__(tag = tag, children = children, props = props, value = None)

    
    def to_html(self):

        if self.tag is None:
            raise ValueError("ParentNode must have a tag")

        if self.children is None:
            raise ValueError("ParentNode must have children")

        result = f"<{self.tag}>"

        for child in self.children:
            result += child.to_html()
        
        result += f"</{self.tag}>"
    
        return result

