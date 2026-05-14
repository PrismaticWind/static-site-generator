from cleanup_and_copy_static import cleanup, copy_static
from generate_content import generate_pages_recursive


def main():
    cleanup("public")
    copy_static("static", "public")
    generate_pages_recursive("content", "template.html", "public")

if __name__ == "__main__":
    main()