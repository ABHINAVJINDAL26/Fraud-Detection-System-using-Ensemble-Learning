# Installation Guide

Complete setup instructions for the Fraud Detection System.

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git (for cloning repository)
- 2GB+ disk space
- 4GB+ RAM (for SMOTE resampling)

## Step 1: Clone Repository

```bash
git clone https://github.com/ABHINAVJINDAL26/Fraud-Detection-System-using-Ensemble-Learning.git
cd Fraud-Detection-System-using-Ensemble-Learning
```

## Step 2: Create Virtual Environment (Recommended)

### Using venv (Python 3.10+)
```bash
python -m venv venv

# Activate on Windows:
venv\Scripts\activate

# Activate on macOS/Linux:
source venv/bin/activate
```

### Using Conda
```bash
conda create -n fraud-detection python=3.10
conda activate fraud-detection
```

## Step 3: Install Dependencies

```bash
pip install --upgrade pip

# Install all requirements
pip install -r requirements.txt
```

### Individual Package Installation (if needed)
```bash
pip install pandas==2.0.3
pip install numpy==1.24.3
pip install scikit-learn==1.3.0
pip install xgboost==2.0.3
pip install imbalanced-learn==0.11.0
pip install shap==0.43.0
pip install matplotlib==3.7.2
pip install seaborn==0.12.2
pip install jupyter==1.0.0
pip install ipykernel==6.25.2
```

## Step 4: Download Dataset

### Option A: Kaggle Command Line (Recommended)

1. Install Kaggle CLI:
```bash
pip install kaggle
```

2. Setup credentials:
   - Go to https://www.kaggle.com/settings/account
   - Click "Create New API Token" (downloads `kaggle.json`)
   - Place in `~/.kaggle/kaggle.json`

3. Download dataset:
```bash
kaggle datasets download -d mlg-ulb/creditcardfraud
unzip creditcardfraud.zip -d data/raw/
rm creditcardfraud.zip
```

### Option B: Manual Download

1. Visit [Kaggle Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
2. Click "Download"
3. Extract `creditcard.csv` to `data/raw/` folder

### Option C: Script Download (requires Kaggle CLI)
```bash
cd data/raw
kaggle datasets download mlg-ulb/creditcardfraud
unzip creditcardfraud.zip
rm creditcardfraud.zip
cd ../..
```

## Step 5: Verify Installation

```bash
# Check Python version
python --version

# Check installed packages
pip list

# Test imports
python -c "import pandas, numpy, sklearn, xgboost, shap; print('All imports successful!')"
```

## Step 6: Launch Jupyter Notebooks

```bash
jupyter notebook notebooks/
```

Then follow the notebooks in order:
1. `01_EDA.ipynb`
2. `02_SMOTE_Resampling.ipynb`
3. `03_Model_Training.ipynb`
4. `04_Evaluation.ipynb`
5. `05_SHAP_Explainability.ipynb`

## Troubleshooting

### Issue: "Permission denied" when activating venv
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
chmod +x venv/bin/activate
source venv/bin/activate
```

### Issue: "No module named 'xgboost'"
```bash
pip install --upgrade xgboost==2.0.3
```

### Issue: Kaggle API authentication failed
```bash
# Verify credentials location
cat ~/.kaggle/kaggle.json  # Or %USERPROFILE%\.kaggle\kaggle.json on Windows

# Fix permissions (Linux/macOS)
chmod 600 ~/.kaggle/kaggle.json
```

### Issue: Out of memory during SMOTE
```python
# Modify notebook to use sampling_strategy < 1.0
from imblearn.over_sampling import SMOTE
smote = SMOTE(sampling_strategy=0.5)  # Upsample to 50% instead of 100%
```

### Issue: Jupyter kernel not found
```bash
python -m ipykernel install --user --name fraud-detection --display-name "Fraud Detection"
```

### Issue: SHAP computation takes too long
```python
# In notebooks, use sample of data for SHAP
import shap
X_sample = X_test.sample(1000, random_state=42)
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_sample)
```

## Optional: Development Dependencies

For contributing or advanced development:

```bash
pip install pytest pytest-cov
pip install black flake8
pip install sphinx sphinx-rtd-theme
```

Then run tests:
```bash
pytest
pytest --cov=src
```

## Docker Installation

If you prefer using Docker:

```bash
# Build image (create Dockerfile first)
docker build -t fraud-detection:latest .

# Run container
docker run -it -p 8888:8888 fraud-detection:latest

# Access Jupyter
# Visit http://localhost:8888 in browser
```

## Next Steps

1. Verify all files are in correct locations
2. Run `01_EDA.ipynb` to test setup
3. Download and place dataset in `data/raw/`
4. Follow notebook sequence
5. Review [README.md](README.md) for project details

## Support

- Check [README.md](README.md) for full documentation
- Review [CONTRIBUTING.md](.github/CONTRIBUTING.md) for guidelines
- Open [GitHub Issues](https://github.com/ABHINAVJINDAL26/Fraud-Detection-System-using-Ensemble-Learning/issues) for problems

---

Happy fraud detecting! 🚀
