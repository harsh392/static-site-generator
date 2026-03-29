from htmlnode import HTMLNode


class LeafNode(HTMLNode):

    def __init__(self, tag, value, props = None):
        super().__init__(value = value, tag = tag, props = props, children = None)

    
    def to_html(self):
        if self.value is None:
            raise ValueError("All leaf nodes must have a value")
        
        if self.tag is None:
            return self.value
        
        html_string = ""
        
        if self.props is None:
            html_string = f"<{self.tag}>{self.value}</{self.tag}>"
        
        else:
            props_value = self.props_to_html()
            html_string = f"<{self.tag}{props_value}>{self.value}</{self.tag}>"

        return html_string

    def __repr__(self):
        return f"tag = {self.tag} , value = {self.value} , props = {self.props}"
