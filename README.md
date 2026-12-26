# CardioCheck — Heart Disease Prediction

A Machine Learning web application that predicts the likelihood of heart disease based on user-provided health parameters.

Built using **Python, Scikit-learn, Flask, HTML and CSS**.

## Overview

CardioCheck uses a Logistic Regression classification model trained on heart health data. Users can enter medical parameters through a simple web interface and receive a model-generated prediction.

## Features

- Predicts heart disease using a trained Logistic Regression model.
- Interactive and user-friendly web interface.
- Data preprocessing and feature encoding.
- Feature scaling using StandardScaler.
- Flask backend for handling predictions.
- Displays prediction results instantly.

## Tech Stack

| Technology   | Purpose          |
|--------------|------------------|
| Python       | Core programming |
| Scikit-learn | Machine Learning |
| Pandas       | Data processing  |
| Joblib       | Model persistence|
| Flask        | Backend          |
| HTML & CSS   | Frontend         |

## Project Structure

```text
CardioCheck/
├── app.py
├── LR_heart.pkl
├── columns.pkl
├── scaler.pkl
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/Charan0167/CardioCheck.git
cd CardioCheck
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the application**

```bash
python app.py
```

Open your browser and visit:

`http://127.0.0.1:5000`

## Machine Learning Model

- **Algorithm:** Logistic Regression
- **Task:** Binary Classification
- **Preprocessing:** One-hot encoding
- **Feature Scaling:** StandardScaler
- **Model Persistence:** Joblib

## Disclaimer

CardioCheck is an educational Machine Learning project. Its predictions are not medical diagnoses and should not be used for medical decisions. Always consult a qualified healthcare professional for medical advice.

## Author

**Charan**

GitHub: [@Charan0167](https://github.com/Charan0167)
