# Electronics Recommender Setup

This project processes electronics data and generates recommendation similarity matrices.

## Setup Instructions

### Windows PowerShell:
```powershell
.\setup_venv.ps1
```

### Windows Command Prompt:
```cmd
setup_venv.bat
```

### Manual Setup:
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# PowerShell:
.\venv\Scripts\Activate.ps1
# Command Prompt:
venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

## Running the Notebook

1. Activate the virtual environment:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

2. Start Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

3. Open `Untitled2.ipynb` and run all cells.

## Output

The notebook generates:
- `data.pkl` - Processed electronics data (final output)
- `similarity.pkl` - Similarity matrix for recommendations

## Requirements

- Python 3.8+
- All dependencies listed in `requirements.txt`
