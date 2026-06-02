# Credit Risk Platform

## Overview

The Credit Risk Platform is a machine learning-based application developed to predict whether a customer is likely to default on a loan. The project uses the Home Credit Default Risk dataset and provides an end-to-end workflow from data preprocessing and model training to prediction and data analysis.

The application also includes a Talk-To-Data feature that allows users to ask predefined business questions and receive answers using SQL queries.
## Dataset

The project uses the Home Credit Default Risk dataset.

Due to GitHub file size considerations, the dataset files are not included in this repository.

Download the dataset from:

https://www.kaggle.com/competitions/home-credit-default-risk/data

Place the files in:

data/application_train.csv
data/application_test.csv


---

## System Architecture

The system follows a modular architecture:

1. Data Loading
2. Data Preprocessing
3. Feature Engineering
4. Model Training (LightGBM)
5. Model Evaluation
6. Prediction Pipeline
7. Talk-To-Data Module
8. Rule Generation Module
9. Streamlit User Interface

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd credit_risk_platform
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Application Screenshots

The following screenshots are included in the project documentation:

* Dashboard
* Prediction Module
* Prediction Results
* Risk Distribution Charts
* Talk-To-Data Module
* Rule Generation Output


---

## Features

* Customer credit risk prediction
* Interactive dashboard
* Talk-To-Data module (Natural Language to SQL)
* Business rule generation
* Streamlit-based web application
* Prediction result download option

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* LightGBM
* SQLite
* Streamlit
* Plotly
## Major Design Decisions

### Model Selection

LightGBM was chosen because it performs well on tabular datasets with a mix of numerical and categorical features while maintaining fast training and prediction speed.

### Database Selection

SQLite was selected due to its simplicity and lightweight nature, making it suitable for local analytics and NL-to-SQL demonstrations.

### User Interface

Streamlit was used to rapidly develop an interactive web application with dashboarding, prediction, and data exploration capabilities.

### Rule Generation

A rule-based insight generation module was included to provide simple business interpretations from dataset statistics.

### Modular Architecture

The project is organized into separate modules for data processing, machine learning, rule generation, and user interface development to improve maintainability and scalability.


---

## Project Workflow

```text
Home Credit Dataset
        |
        v
   Data Loading
        |
        v
 Data Preprocessing
        |
        v
 Model Training
        |
        v
 -------------------------
 |          |            |
Prediction Dashboard Talk-To-Data
```

---

## Data Preprocessing

The preprocessing stage includes:

* Handling missing values
* Encoding categorical features
* Preparing the dataset for model training
* Creating features suitable for machine learning algorithms

---

## Model Training

A LightGBM Classifier was used for training the credit risk model.

Key points:

* Train-test split with stratification
* Class imbalance handled using class weights
* Probability-based risk prediction

---

## Model Performance

The trained model achieved:

**ROC-AUC Score: 0.7565**

This score indicates that the model can reasonably distinguish between default and non-default customers.

---

## Talk-To-Data Module

The application supports the following business queries:

* total customers
* average credit
* average income
* default customers
* non default customers
* default rate

The query is converted into SQL and executed on the SQLite database.

---

## Rule Derivation Module

The project also includes a simple rule generation module that derives business insights from the dataset.

Example:

* Higher credit amounts require additional risk assessment.

---

## Running the Project

### Train the Model

```bash
python src/ml/train.py
```

### Evaluate the Model

```bash
python src/ml/evaluate.py
```

### Run Prediction Module

```bash
python src/ml/predict.py
```

### Run Talk-To-Data Module

```bash
python src/talk_to_data/nl_to_sql.py
```

### Launch the Web Application

```bash
streamlit run ui/app.py
```

---

## Project Structure

```text
credit_risk_platform/

├── data/
├── models/
├── src/
│   ├── data/
│   ├── ml/
│   ├── rules/
│   ├── talk_to_data/
│   └── utils/
├── ui/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## Future Improvements

* More advanced natural language query support
* Explainable AI features
* Real-time prediction service
* Cloud deployment
* Automated model retraining

---

## Conclusion

This project demonstrates how machine learning can be used to assess customer credit risk and provide useful business insights through an interactive and user-friendly application.
