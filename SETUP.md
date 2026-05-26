# Complete Local Setup Guide

This project is a Streamlit web app for predicting diabetes, heart disease, and Parkinson's disease using pre-trained scikit-learn models.

## Project Structure

```text
Multi_Disease_Classify/
|-- app.py                         # Streamlit application entry point
|-- requirements.txt               # Python packages needed to run the app
|-- Readme.md                      # Project overview
|-- data/                          # CSV datasets used by the notebooks
|-- notebooks/                     # Model training / exploration notebooks
`-- saved_models/                  # Pre-trained .sav model files used by app.py
```

The app depends on the files inside `saved_models/`. Keep that folder in the project root.

## Prerequisites

Install these before running the project:

- Git
- Python 3.10 or 3.11
- A terminal such as PowerShell, Command Prompt, Terminal, or Git Bash

Python 3.10 or 3.11 is recommended because the saved pickle model files were created with scikit-learn and may be sensitive to major package/version changes.

## 1. Clone The Repository

If you have not cloned it yet:

```bash
git clone https://github.com/cretos20/Multi_Disease_Classify.git
cd Multi_Disease_Classify
```

If you already cloned it, open a terminal in the project folder:

```bash
cd "D:\Latest Projects\mdps"
```

## 2. Check Python Installation

On Windows:

```powershell
py --version
```

On macOS or Linux:

```bash
python3 --version
```

If Python is not installed, download it from:

```text
https://www.python.org/downloads/
```

During Windows installation, enable:

```text
Add python.exe to PATH
```

Close and reopen your terminal after installing Python.

## 3. Create A Virtual Environment

From the project root, create an isolated Python environment.

Windows PowerShell:

```powershell
py -m venv .venv
```

macOS / Linux:

```bash
python3 -m venv .venv
```

## 4. Activate The Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the same terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

macOS / Linux:

```bash
source .venv/bin/activate
```

After activation, your terminal prompt should show `(.venv)`.

## 5. Upgrade Packaging Tools

```bash
python -m pip install --upgrade pip setuptools wheel
```

## 6. Install App Dependencies

```bash
pip install -r requirements.txt
```

The current `requirements.txt` installs:

- `numpy`
- `scikit-learn`
- `streamlit`
- `streamlit-option-menu`

## 7. Run The Streamlit App

```bash
streamlit run app.py
```

Streamlit should print a local URL similar to:

```text
http://localhost:8501
```

Open that URL in your browser.

## 8. Using The App

The sidebar has three prediction pages:

- Diabetes Prediction
- Heart Disease Prediction
- Parkinsons Prediction

Enter numeric values in all fields for the selected disease and click the result button. Empty or non-numeric fields will cause a conversion error because `app.py` converts every input to `float`.

## 9. Optional Notebook Setup

The app can run without notebooks, but the notebooks are useful if you want to inspect or retrain the models.

Install notebook dependencies:

```bash
pip install pandas jupyter
```

Then start Jupyter:

```bash
jupyter notebook
```

Open one of these files:

- `notebooks/Diabetes_Prediction.ipynb`
- `notebooks/Heart_Disease_Prediction.ipynb`
- `notebooks/Parkinsons_Disease_Detection.ipynb`

The notebooks use the datasets in `data/` and create model files with Python `pickle`.

## 10. Optional: Recreate Saved Models

The Streamlit app loads these files:

```text
saved_models/diabetes_model.sav
saved_models/heart_disease_model.sav
saved_models/parkinsons_model.sav
```

If you retrain models in the notebooks, save the new `.sav` files with the same names in `saved_models/` so `app.py` can load them without code changes.

## Troubleshooting

### `py --version` says no Python is installed

Install Python from `https://www.python.org/downloads/`, enable `Add python.exe to PATH`, then reopen the terminal.

### `streamlit` is not recognized

Make sure the virtual environment is activated, then reinstall dependencies:

```bash
pip install -r requirements.txt
```

You can also run Streamlit through Python:

```bash
python -m streamlit run app.py
```

### PowerShell cannot activate `.venv`

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

This changes the policy only for the current PowerShell process.

### Model loading fails

Check that the `saved_models/` folder exists and contains all three `.sav` files. Run the app from the project root:

```bash
streamlit run app.py
```

### Prediction fails after clicking a button

Every input field must contain a numeric value. The app currently does not validate blank text fields before converting them to floats.

### Pickle or scikit-learn version warning

Pickled scikit-learn models can warn or fail if loaded with a very different scikit-learn version than the one used to create them. If this happens, try using Python 3.10 or 3.11 and reinstall dependencies in a fresh virtual environment.

## Quick Start Summary

Windows PowerShell:

```powershell
cd "D:\Latest Projects\mdps"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
streamlit run app.py
```

macOS / Linux:

```bash
cd Multi_Disease_Classify
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
streamlit run app.py
```
