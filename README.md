# 💳 End-to-End German Credit Risk Assessment App

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](#)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
[![Pandas](https://img.shields.io/badge/Pandas-v2.0%2B-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-v1.20%2B-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-v3.5%2B-11557c)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-v0.12%2B-3776ab)](https://seaborn.pydata.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-v1.0%2B-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
![License](https://img.shields.io/badge/License-MIT-green)

An end-to-end Data Science and Machine Learning project that evaluates applicant creditworthiness. This repository covers the complete project lifecycle: from **in-depth Exploratory Data Analysis (EDA)** and data preprocessing to model optimization using `ExtraTreesClassifier` and deployment via an interactive Streamlit web application.

---

## 📌 Business Problem

Financial institutions face significant capital losses from default risks on unpaid loans. Assessing credit risk accurately allows lenders to:
- Minimize default rates by identifying high-risk applicants early.
- Streamline approval processes for low-risk applicants.
- Make data-driven lending decisions based on applicant financial profiles (e.g., account balance tiers, loan duration, credit amount).

This project automates the assessment using the **German Credit Risk Dataset**, providing real-time predictions (*Good* vs. *Bad* risk) along with probabilistic confidence scores.

---

## 🔍 Exploratory Data Analysis (EDA) & Insights

Prior to model training, rigorous data exploration was conducted using **Pandas**, **NumPy**, **Matplotlib**, and **Seaborn** to uncover patterns, correlation structures, and feature distributions:

- **Demographic & Distribution Analysis**: Visualized age and credit amount distributions using Seaborn KDE plots and histogram overlays.
- **Categorical Risk Profiles**: Analyzed default ratios across housing situations, checking account statuses, and savings tiers via stacked bar charts and Seaborn `catplot`.
- **Correlation & Anomaly Detection**: Applied statistical heatmaps and boxplots to detect outliers in high-duration, large-sum credit applications.
- **Data Preprocessing**: Handled missing categorical values and transformed skewed financial values to prepare inputs for tree-based ensemble modeling.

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

- **Language**: [Python](https://www.python.org/)
- **Data Wrangling & Analysis**: [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Data Visualization**: [Matplotlib](https://matplotlib.org/), [Seaborn](https://seaborn.pydata.org/)
- **Machine Learning**: [Scikit-Learn](https://scikit-learn.org/) (`ExtraTreesClassifier`, `LabelEncoder`)
- **Model Serialization**: [Joblib](https://joblib.readthedocs.io/)
- **Web Deployment**: [Streamlit](https://streamlit.io/)
git clone [https://github.com/YOUR_USERNAME/End-to-End-Data-Science-Machine-Learning-Project-Analyzing-German-Credit-Data.git](https://github.com/YOUR_USERNAME/End-to-End-Data-Science-Machine-Learning-Project-Analyzing-German-Credit-Data.git)
cd End-to-End-Data-Science-Machine-Learning-Project-Analyzing-German-Credit-Data
