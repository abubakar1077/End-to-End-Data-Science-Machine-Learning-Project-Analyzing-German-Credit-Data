# 💳 End-to-End German Credit Risk Assessment App

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](#) 
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-v1.0%2B-orange)
![License](https://img.shields.io/badge/License-MIT-green)

An end-to-end Data Science and Machine Learning project that evaluates applicant creditworthiness. This repository covers the complete project lifecycle: from Exploratory Data Analysis (EDA) and preprocessing to model optimization using `ExtraTreesClassifier` and deployment via an interactive Streamlit web application.

---

## 📌 Business Problem

Financial institutions face significant capital losses from default risks on unpaid loans. Assessing credit risk accurately allows lenders to:
- Minimize default rates by identifying high-risk applicants early.
- Streamline approval processes for low-risk applicants.
- Make data-driven lending decisions based on financial profiles (e.g., account status, duration, credit amount).

This project automates the assessment using the **German Credit Risk Dataset**, providing real-time predictions (*Good* vs. *Bad* risk) along with probabilistic confidence scores.

---

## 🎯 Key Features & Highlights

- **Data Processing Pipeline**: Categorical feature transformation using Scikit-Learn `LabelEncoder` artifacts for seamless inference.
- **Machine Learning Architecture**: Ensemble-based `ExtraTreesClassifier` trained to handle non-linear feature interactions and categorical variance.
- **Interactive UI**: Custom Streamlit application allowing recruiters and risk analysts to input customer attributes and view predictions instantly.
- **Model Explainability Panel**: Includes a built-in inspection utility in the web application displaying raw feature inputs and output class probabilities ($P(\text{Good})$ vs $P(\text{Bad})$).

---

## 📊 Dataset & Feature Overview

The model is trained on 8 core demographic and financial attributes:

| Feature | Description | Type |
| :--- | :--- | :--- |
| **Age** | Customer age in years | Numerical |
| **Sex** | Gender (`male`, `female`) | Categorical |
| **Job** | Employment qualification level (0 to 3) | Categorical / Ordinal |
| **Housing** | Housing situation (`own`, `rent`, `free`) | Categorical |
| **Saving Accounts** | Savings tier (`little`, `moderate`, `quite rich`, `rich`) | Categorical / Ordinal |
| **Checking Account** | Checking balance tier (`little`, `moderate`, `rich`) | Categorical / Ordinal |
| **Credit Amount** | Loan amount requested | Numerical |
| **Duration** | Loan duration in months | Numerical |

---

## ⚙️ Tech Stack & Tools

- **Language**: Python
- **Data Manipulation & EDA**: `pandas`, `numpy`
- **Machine Learning**: `scikit-learn` (`ExtraTreesClassifier`, `LabelEncoder`)
- **Model Serialization**: `joblib`
- **Web Deployment**: `streamlit`
---


git clone [https://github.com/YOUR_USERNAME/End-to-End-Data-Science-Machine-Learning-Project-Analyzing-German-Credit-Data.git](https://github.com/YOUR_USERNAME/End-to-End-Data-Science-Machine-Learning-Project-Analyzing-German-Credit-Data.git)
cd End-to-End-Data-Science-Machine-Learning-Project-Analyzing-German-Credit-Data
