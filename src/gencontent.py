import os 
from block_markdown import markdown_to_html_node
from pathlib import Path


def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:]  # how do you remove the first 2 chars?
    raise Exception("no title found")


def generate_page(from_path, template_path, dest_path, basepath):

    f1 = open(from_path, 'r')
    f1 = f1.read()
    f2 = open(template_path, 'r')
    f2 = f2.read()

    content = markdown_to_html_node(f1).to_html()

    title = extract_title(f1)

    f2 = f2.replace('{{ Title }}', title)
    f2 = f2.replace('{{ Content }}', content)

    f2 = f2.replace('href="/', 'href="' + basepath)
    f2 = f2.replace('src="/', 'src="' + basepath)

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    
    out = open(dest_path, 'w')
    out.write(f2)
    out.close()

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):

    for from_path in os.listdir(dir_path_content):
        dir_path = os.path.join(dir_path_content, from_path)
        dest_path = os.path.join(dest_dir_path, from_path)


        if os.path.isfile(dir_path):

            dest_path = Path(dest_path)
            dest_path = dest_path.with_suffix('.html')
            generate_page(dir_path, template_path, dest_path, basepath)
        else:
            generate_pages_recursive(dir_path, template_path, dest_path, basepath)