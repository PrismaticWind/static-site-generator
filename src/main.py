import sys

from cleanup_and_copy_static import cleanup, copy_static
from generate_content import generate_pages_recursive



def main():
    if len(sys.argv) == 1:
        basepath = "/"
    else:
        basepath = sys.argv[1]

    cleanup("public")
    copy_static("static", "public")

    dir_path_content = "./content"
    template_path = "./template.html"
    dest_dir_path = "./docs"
    generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath)

if __name__ == "__main__":
    main()