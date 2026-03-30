from crawler.tree_builder import build_tree
from crawler.file_collector import collect_files
from crawler.reader import read_file
import os

ROOT_PROJECT_PATH = r"C:\Users\akhilsivalasetty\OneDrive - Nagarro\Desktop\non useful\The Amway demo\AST Assignment\py_static_analyzerr"
OUTPUT_FILE = "ast.md"

def main():
    with open(OUTPUT_FILE, "w", encoding="utf-8") as output:

        # 1. Write project structure
        output.write("PROJECT STRUCTURE\n")
        output.write("=================\n")
        output.write(build_tree(ROOT_PROJECT_PATH))
        output.write("\n\n\n")

        # 2. Write file contents
        output.write("FILE CONTENTS\n")
        output.write("=============\n\n")

        files = collect_files(ROOT_PROJECT_PATH)

        for file_path in files:
            relative_path = os.path.relpath(file_path, ROOT_PROJECT_PATH)
            extension = os.path.splitext(file_path)[1].replace(".", "")

            output.write(f"## File: {relative_path}\n\n")
            output.write(f"```{extension}\n")
            output.write(read_file(file_path))
            output.write("\n```\n\n")

    print(f"✅ Done! Output saved as {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
