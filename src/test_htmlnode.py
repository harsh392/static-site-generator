import unittest

from htmlnode import HTMLNode


class HTMLTestNode(unittest.TestCase):
    def test_one_prop(self):
        node = HTMLNode(props={"href": "https://www.google.com"})
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com"')


if __name__ == "__main__":
    unittest.main()