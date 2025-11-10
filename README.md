
# Financial Fraud Detetction
•Description:
Developed and deployed a complete Machine Learning (ML) pipeline to classify mobile money transactions as either fraudulent or legitimate. The solution addresses the critical financial problem of class imbalance and is deployed as a user-friendly, real-time prediction application.

•Technologies Used:
Python, Scikit-learn (Pipeline, ColumnTransformer, Logistic Regression), Pandas, NumPy, Joblib, Streamlit (for deployment).




## Screenshots

![App Screenshot](https://github.com/ajshetty96/Financial_FraudDetection/blob/main/Screenshot%202025-11-10%20at%206.25.54%20PM.png)

## Dataset Link
https://www.kaggle.com/datasets/amanalisiddiqui/fraud-detection-dataset?resource=download


## Project Structure

## 📂 Project Structure

```bash
Financial_Fraud_Detection/
|
|-- data/
|   |-- AI_machine_learning_dataset.csv
|
|-- notebooks/
|   |-- 01_Model_Training_Analysis.ipynb  # The Jupyter Notebook/Analysis Script
|
|-- src/
|   |-- fraud_detection.py                # The Streamlit Web App code
|
|-- models/
|   |-- fraud_detection_pipeline.pickle   # The saved, trained ML pipeline
|
|-- .gitignore
|-- README.md
