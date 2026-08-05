# Used Car Price Prediction using Machine Learning

## Overview

This project is a Machine Learning application developed for the **CIS 6005 – Computational Intelligence** module. The objective is to predict the selling price of a used car using historical vehicle information.

The solution was developed using Python and Scikit-learn by participating in the Kaggle competition:

**Used Car Price Prediction Competition**

Dataset:
https://www.kaggle.com/competitions/sch2-reg-2026-d1-3

The project includes:

- Data preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Random Forest Regression model
- Model evaluation
- Prediction application
- Kaggle submission

---

## Project Structure

```
UsedCarPricePrediction
│
├── app.py
├── encoders.pkl
├── requirements.txt
├── mark-esther.ipynb
└── README.md
```

---

## Technologies Used

- Python 3.x
- Pandas
- NumPy
- Scikit-learn
- Flask
- Pickle
- Kaggle Notebook

---

## Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis
4. Feature Engineering
5. Label Encoding
6. Model Training
7. Model Evaluation
8. Kaggle Submission
9. Deployment

---

## Model

Algorithm Used:

- Random Forest Regressor

The model was selected due to its ability to handle nonlinear relationships, reduce overfitting, and provide strong regression performance on structured datasets.

---

## Features Used

Examples of features include:

- Manufacturing Year
- Kilometers Driven
- Fuel Type
- Transmission
- Seller Type
- Owner Type
- Mileage
- Engine Capacity
- Maximum Power
- Number of Seats

---

## Dataset

The dataset is provided by the Kaggle competition.

Download the dataset from:

https://www.kaggle.com/competitions/sch2-reg-2026-d1-3

Files provided by Kaggle include:

- train.csv
- test.csv
- sample_submission.csv

These files are **not included** in this repository due to size and Kaggle competition rules.

---

## Installation

Clone the repository

```bash
git clone https://github.com/AME2158/UsedCarPricePrediction.git
```

Move into the project folder

```bash
cd UsedCarPricePrediction
```

Install the required packages

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Flask application

```bash
python app.py
```

Then open your browser and visit

```
http://127.0.0.1:5000
```

---

## Kaggle Competition

Competition Link

https://www.kaggle.com/competitions/sch2-reg-2026-d1-3

---

## Notes

The trained model file is **not included** in this repository because it exceeds GitHub's maximum file size limit (100 MB).

To recreate the model:

1. Download the dataset from Kaggle.
2. Open `mark-esther.ipynb`.
3. Run all notebook cells.
4. Train the model.
5. Save the trained model locally.

---

## Author

Student ID: **ST20360360**

Module:

CIS 6005 – Computational Intelligence

Academic Year:

2025–2026

---

## License

This repository was created for academic purposes only.
