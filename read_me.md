# Tips for Data Analyst Report
# create a file read_me.md

# This repository contains a collection of tips and best practices for creating effective data analyst Reports. Whether you're a beginner or an experienced analyst, these tips will help you communicate your findings clearly and effectively.

## Installation: Create a Python virtual environment

### 1) Create the venv

```bash
python -m venv .venv
```

### 2) Activate the venv

#### On Windows (PowerShell)
```powershell
.\.venv\Scripts\Activate.ps1
```

#### On Windows (Command Prompt)
```cmd
.\.venv\Scripts\activate.bat
```

#### On Git Bash / WSL / macOS / Linux
```bash
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

## 2. Create a Jupyter Notebook

```bash
# create a ipynb file
mkdir scripts
cd scripts
touch 01_data_analysis.ipynb
```