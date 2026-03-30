import os

IGNORE_DIRS = {".venv", "__pycache__", ".git"}

def build_tree(root_path):
    tree_lines = []

    for root, dirs, files in os.walk(root_path):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]

        level = root.replace(root_path, "").count(os.sep)
        indent = "│   " * level
        tree_lines.append(f"{indent}├── {os.path.basename(root)}/")

        sub_indent = "│   " * (level + 1)
        for file in files:
            tree_lines.append(f"{sub_indent}├── {file}")

    return "\n".join(tree_lines)
