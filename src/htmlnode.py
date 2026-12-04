


class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.props = props
        self.children = children
        self.value = value


    def to_html(self):

        raise NotImplementedError("not implemented")

    def props_to_html(self):
        final_str = ""
        if not self.props:
            return ""
        for key, value in self.props.items():
            final_str += f' {key}="{value}"'
        return final_str

    def __repr__(self):
        return f"HTMLNode:(tag={self.tag}, value={self.value}, children={self.children}, props={self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag=tag, value=value, children=None, props=props)
    def to_html(self):
        if self.value is None:
            raise ValueError("all leaf nodes must have a value")
        if not self.tag:
            return self.value
        return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'

    def __repr__(self):
        return f"LeafNode:(tag={self.tag}, value={self.value}, props={self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, value=None, children=children, props=props)
    def to_html(self):
        if not self.tag:
            raise ValueError("all parent nodes must have a tag")
        if self.children is None:
            raise ValueError("all parent nodes must have a child")

        opening_tag = f"<{self.tag}{self.props_to_html()}>"
        closing_tag = f"</{self.tag}>"
        child_html = ""

        for child in self.children:
            child_html += child.to_html()
        return f"{opening_tag}{child_html}{closing_tag}"
