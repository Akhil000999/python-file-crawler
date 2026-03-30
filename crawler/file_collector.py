import os

IGNORE_DIRS = {".venv", "__pycache__", ".git"}
ALLOWED_EXTENSIONS = {".py", ".html"}

def collect_files(root_path):
    collected = []

    for root, dirs, files in os.walk(root_path):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]

        for file in files:
            if os.path.splitext(file)[1] in ALLOWED_EXTENSIONS:
                collected.append(os.path.join(root, file))

    return collected
