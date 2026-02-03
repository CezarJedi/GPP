# Python Project Generator

This Python script automatically generates new Python projects with:  
- A template `main.py` file  
- A template Jupyter notebook `main.ipynb`  

Each new project is automatically numbered (`ProjectPy_1`, `ProjectPy_2`, etc.) based on existing projects in the target directory.

## Requirements / Dependencies

- Python 3.10 or newer (tested on 3.13.5)  
- Libraries: No external libraries required (uses only standard Python libraries like `os` and `json`)  

## Usage

1. Edit the `base_path` and `prefix` variables in `create_project.py` to match your system.  
2. Run the script:

```bash
python create_project.py
