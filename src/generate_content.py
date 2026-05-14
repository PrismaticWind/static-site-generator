import os
from pathlib import Path

from markdown_blocks import get_heading_level, markdown_to_html_node



def extract_title(md):
    lines = md.split("\n")
    for line in lines:
        level = get_heading_level(line)
        if level == 1 and len(line) > level and line[level] == " ":
            title = line[1:].strip()
            return title
    raise Exception("Wrong header")


def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    
    with open(from_path) as f:
        md_contents = f.read()
    with open(template_path) as f:
        template = f.read()

    html_str = markdown_to_html_node(md_contents).to_html()
    title = extract_title(md_contents)
    page = template.replace("{{ Title }}", title).replace("{{ Content }}", html_str)
    page = page.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')

    dest_dir = os.path.dirname(dest_path)
    os.makedirs(dest_dir, exist_ok=True)
    
    with open(dest_path, "w") as f:
        f.write(page)


def generate_pages_recursive(from_path, template_path, dest_path, basepath):
    source_dir = Path(from_path)
    dest_dir = Path(dest_path)

    for source_item in source_dir.iterdir():
        dest_item = dest_dir / source_item.name

        if source_item.is_dir():
            dest_item.mkdir(parents=True, exist_ok=True)
            generate_pages_recursive(source_item, template_path, dest_item, basepath)

        elif source_item.is_file() and source_item.suffix == ".md":
            dest_html = dest_item.with_suffix(".html")
            generate_page(source_item, template_path, dest_html, basepath)
        
