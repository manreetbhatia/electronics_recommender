"""
Script to run the notebook and generate pickle files.
This ensures all cells execute in order and generates the final data.pkl file.
"""
import subprocess
import sys
import os

def run_notebook():
    """Execute the notebook using nbconvert"""
    notebook_path = "Untitled2.ipynb"
    
    if not os.path.exists(notebook_path):
        print(f"Error: {notebook_path} not found!")
        return False
    
    print("Executing notebook...")
    try:
        # Execute notebook
        result = subprocess.run(
            ["jupyter", "nbconvert", "--to", "notebook", "--execute", 
             "--inplace", notebook_path],
            capture_output=True,
            text=True,
            check=True
        )
        print("Notebook executed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error executing notebook: {e}")
        print(f"Output: {e.stdout}")
        print(f"Error: {e.stderr}")
        return False
    except FileNotFoundError:
        print("Error: jupyter not found. Make sure you've activated the virtual environment and installed requirements.")
        return False

if __name__ == "__main__":
    success = run_notebook()
    if success:
        if os.path.exists("data.pkl"):
            print("\n✓ data.pkl file generated successfully!")
        else:
            print("\n⚠ Warning: data.pkl file was not created. Check notebook execution.")
    sys.exit(0 if success else 1)
