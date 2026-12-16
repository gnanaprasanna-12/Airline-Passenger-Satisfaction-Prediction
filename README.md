# Airline-Passenger-Satisfaction-Prediction
End-to-end Machine Learning project to predict airline passenger satisfaction using Random Forest and Streamlit.
## Project Overview
This project aims to predict airline passenger satisfaction using Machine Learning classification algorithms. It analyzes passenger details, travel information, flight delays, and service ratings to classify passengers as **Satisfied** or **Neutral or Dissatisfied**.

The project follows an end-to-end Machine Learning workflow, from data exploration and preprocessing to model training, evaluation, hyperparameter tuning, and deployment using Streamlit.

## Problem Statement
Airline passenger satisfaction plays an important role in improving service quality and customer experience. This project uses historical passenger data to identify satisfaction patterns and predict passenger satisfaction based on their recorded travel experience.

## Dataset
- Total records: 129,880
- Original columns: 24
- Target variable: `Satisfaction`
- Missing values: 393 in `Arrival Delay`

The target variable contains two categories:
- Neutral or Dissatisfied
- Satisfied

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Workflow
1. Problem Understanding
2. Data Collection
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Defining Features and Target
6. Train-Test Split
7. Data Preprocessing
8. Model Building and Evaluation
9. Hyperparameter Tuning
10. Best Model Selection
11. Model Saving and Loading
12. Streamlit Deployment

## Algorithms Implemented
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- K-Nearest Neighbors (KNN)

## Model Performance

| Algorithm | Accuracy |
|---|---:|
| Logistic Regression | 87.81% |
| Decision Tree | 94.83% |
| Random Forest | 96.21% |
| KNN | 92.57% |
| Tuned Random Forest | **96.31%** |

The Tuned Random Forest model achieved the highest test accuracy of **96.31%**.

## Best Model
Random Forest Classifier with hyperparameter tuning using RandomizedSearchCV.

The complete preprocessing and classification pipeline was saved using Joblib.

## Streamlit Application
The application allows users to enter passenger details, travel information, and service ratings to receive a satisfaction prediction.

## How to Run the Project

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder
```bash
cd Airline-Passenger-Satisfaction-Prediction
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit
