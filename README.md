
# Laptop Price Prediction Using Machine Learning

## 1. Project Overview

Laptop Price Prediction is a Machine Learning regression project that predicts laptop prices based on hardware specifications.

The project uses different regression algorithms to identify the best-performing model and deploys the selected model using Gradio.

## 2. Problem Statement

Laptop prices vary depending on hardware specifications such as processor speed, RAM size, storage capacity, screen size, and weight.

Customers often find it difficult to estimate the price of a laptop based on its specifications.

This project aims to develop a Machine Learning model that predicts laptop prices using these hardware features.

## 3. Business Objective

- Help customers estimate laptop prices.
- Help retailers make better pricing decisions.
- Identify the relationship between hardware specifications and laptop prices.
- Build an interactive application for laptop price prediction.

## 4. Dataset Description

Dataset Name: Laptop_Cleaned.csv

Target Variable: Price

Input Features:

| Feature | Description |
|---|---|
| Processor_Speed | Processor speed in GHz |
| RAM_Size | RAM capacity in GB |
| Storage_Capacity | Storage capacity in GB |
| Screen_Size | Screen size in inches |
| Weight | Laptop weight in kg |

## 5. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Gradio
- Jupyter Notebook

## 6. Machine Learning Workflow

### Step 1: Data Loading
Loaded the laptop dataset using Pandas.

### Step 2: Data Preprocessing
- Checked missing values.
- Removed duplicate records.
- Handled missing target values.
- Checked data types and statistical information.

### Step 3: Exploratory Data Analysis (EDA)
Performed data visualization using:
- Histograms
- Correlation Heatmap
- Box Plots
- Scatter Plots
- Regression Plots

### Step 4: Feature Selection
Selected the following input features:
- Processor_Speed
- RAM_Size
- Storage_Capacity
- Screen_Size
- Weight

Target variable: Price.

### Step 5: Train-Test Split
Split the dataset into:
- 80% Training Data
- 20% Testing Data

### Step 6: Model Building

Implemented the following regression algorithms:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Gradient Boosting Regressor

### Step 7: Model Evaluation

Evaluated model performance using:

- MAE (Mean Absolute Error)
- MSE (Mean Squared Error)
- RMSE (Root Mean Squared Error)
- R² Score

### Step 8: Model Selection

Compared all four models and selected the best-performing model based on the lowest RMSE.

### Step 9: Model Saving

Saved the selected model using Joblib as:

`best_model.pkl`

### Step 10: Gradio Deployment

Developed an interactive Gradio application where users can enter laptop specifications and receive an estimated laptop price.

## 7. Project Structure

Laptop_Price_Prediction/

├── dataset/

│   └── Laptop_Cleaned.csv

├── notebooks/

│   └── Laptop_Price_Prediction.ipynb

├── models/

│   └── best_model.pkl

├── app.py

├── requirements.txt

└── README.md

## 8. Installation and Setup

### Step 1: Clone or download the project

Download the project folder to your computer.

### Step 2: Install required libraries

Run the following command:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Jupyter Notebook

Open the notebook:

`Laptop_Price_Prediction.ipynb`

Execute the cells to preprocess the data, train models, evaluate performance, and save the best model.

### Step 4: Run the Gradio Application

Open the terminal in the main project folder and execute:

```bash
python app.py
```

### Step 5: Open the Application

Open the local URL displayed in the terminal:

http://127.0.0.1:7860

## 9. Application Usage

1. Open the Gradio application.
2. Enter the processor speed.
3. Enter the RAM size.
4. Enter the storage capacity.
5. Enter the screen size.
6. Enter the laptop weight.
7. Click Submit.
8. View the predicted laptop price.

## 10. Project Outcome

The project provides an interactive Machine Learning application that estimates laptop prices based on hardware specifications.

It demonstrates the complete Machine Learning workflow, including data preprocessing, exploratory data analysis, model training, evaluation, model selection, saving, and deployment.

## 11. Future Enhancements

- Include additional laptop brands.
- Add processor and graphics card categories.
- Improve prediction performance through hyperparameter tuning.
- Deploy the application online.
- Develop a more advanced user interface.

## 12. Conclusion

This project demonstrates how Machine Learning regression algorithms can be used to predict laptop prices based on hardware specifications.

The deployed Gradio application allows users to enter laptop details and obtain estimated prices through a simple and interactive interface.
