import os
import json

# Base directory where new Python projects will be created
base_path = r"C:\_Programe_Cezar\Python"

# Prefix for project folder names
prefix = "ProjectPy_"

nr = 1
while os.path.exists(os.path.join(base_path, prefix + str(nr))):
    nr += 1

project_path = os.path.join(base_path, prefix + str(nr))
os.makedirs(project_path)

main_py = os.path.join(project_path, "main.py")
with open(main_py, "w", encoding="utf-8") as f:
    f.write(f"# main.py\n\nprint('Hello World')\n")

main_ipynb = os.path.join(project_path, "main.ipynb")
notebook_content = {
    "cells": [
        {
            "cell_type": "code",
            "metadata": {},
            "source": [f"print('Hello World')"],
            "outputs": [],
            "execution_count": None
        }
    ],
    "metadata": {},
    "nbformat": 4,
    "nbformat_minor": 5
}

with open(main_ipynb, "w", encoding="utf-8") as f:
    json.dump(notebook_content, f, indent=4)

print(f"Created new Python project with .py file and Jupyter notebook: {project_path}")