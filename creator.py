import sys
import os
import pathlib
from pages import page_files
from routes import routes_files
from UI import UI_files
from utils import utils_files
from db import db_files
from mains import other_files

# Define folder list and file mappings
paths = ["pages", "routes", "utils", "UI", "comps", "db"]
files = {
    "pages": page_files,
    "routes": routes_files,
    "UI": UI_files,
    "utils": utils_files,
    "db": db_files,
    "others": other_files,
}

def create_dirs(project_name, dr):
    """Create a subdirectory (with __init__.py)."""
    path = pathlib.Path(project_name) / dr
    path.mkdir(parents=True, exist_ok=True)
    (path / "__init__.py").write_text("")  # make it a package
    return path

def create_files(project_name):
    """Create files in each directory with given content."""
    for dr, file_dict in files.items():
        if not dr == 'others': 
            dir_path = create_dirs(project_name, dr)
        for fname, content in file_dict.items():
            if not dr == 'others':
                file_path = dir_path / f"{fname}.py" # type: ignore
            else:
                file_path = project_name + '/' + f"{fname.upper()}.py"
            with open(file_path, "w", encoding="utf-8") as fl:
                fl.write(content)
            print(f"✅ Created {file_path}")

def main():
    print(sys.argv)
    if len(sys.argv) < 2:
        print("Usage: python -m creator make [project_name]")
        return

    command = sys.argv[1]

    if command == "make":
        if len(sys.argv) < 3:
            print("Please provide a project name.")
            return

        project_name = sys.argv[2]
        print(f"🚀 Creating project: {project_name}")
        os.makedirs(project_name, exist_ok=True)

        # Create empty folder structure for comps & db
        for p in paths:
            os.makedirs(f"{project_name}/{p}", exist_ok=True)

        # Create base files
        create_files(project_name)

        print(f"\n✨ Project '{project_name}' created successfully!\n")

    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()
