from markdown_to_html_node import markdown_to_html_node
from extract_title import extract_title
import os
from pathlib import Path



def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path) as f:
        from_md = f.read()
    with open(template_path) as f:
        template = f.read()

    from_html = markdown_to_html_node(from_md).to_html()

    print(f"Generating page for: {from_path}")


    title = extract_title(from_md)

    page_body = template.replace("{{ Title }}", title)
    full_page = page_body.replace("{{ Content }}", from_html)
    full_page = full_page.replace('href="/', f'href="{basepath}')
    full_page = full_page.replace('src="/', f'src="{basepath}')

    destination = os.path.dirname(dest_path)
    os.makedirs(destination, exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(full_page)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    content_folder = os.listdir(dir_path_content)

    for content in content_folder:
       from_path = os.path.join(dir_path_content, content)
       dest_path = os.path.join(dest_dir_path, content)

       if os.path.isfile(from_path):
           file_path = Path(dest_path)
           new_path = file_path.with_suffix(".html")
           generate_page(from_path, template_path, new_path, basepath)
       else:
           generate_pages_recursive(from_path, template_path, dest_path, basepath)
