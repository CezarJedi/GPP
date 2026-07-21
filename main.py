#!/usr/bin/env python3

from pathlib import Path
import json
import subprocess

# Base directory
BASE_DIR = Path.home() / "_ProgrameCezar" / "Python" / "_ProblemeML"
BASE_DIR.mkdir(parents=True, exist_ok=True)

PREFIX = "ProiectPy_"

nr = 1
while (BASE_DIR / f"{PREFIX}{nr}").exists():
    nr += 1

project_path = BASE_DIR / f"{PREFIX}{nr}"
project_path.mkdir()

(project_path / "main.py").write_text(
    "# main.py\n\nprint('Hello World')\n",
    encoding="utf-8"
)

notebook_content = {
    "cells": [{
        "cell_type": "code",
        "metadata": {},
        "source": ["print('Hello World')"],
        "outputs": [],
        "execution_count": None
    }],
    "metadata": {},
    "nbformat": 4,
    "nbformat_minor": 5
}

with open(project_path / "main.ipynb", "w", encoding="utf-8") as f:
    json.dump(notebook_content, f, indent=4)

print(f"Created: {project_path}")

subprocess.Popen(["code", str(project_path)])