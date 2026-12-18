
# 🌤️ DELHI WEATHER FORECASTING USING TIME SERIES



---

## 📌 PROJECT OVERVIEW

This project focuses on weather forecasting using historical weather data for Delhi, India.

It uses **Time Series Analysis** and **Machine Learning** to predict the next day's average temperature based on historical weather patterns.

The project includes data cleaning, exploratory data analysis, feature engineering, model training, evaluation, and deployment using **Streamlit**.


---

## 🎯 PROJECT OBJECTIVES

- Analyze historical weather data.
- Identify trends, seasonal patterns, and anomalies.
- Create lag features and rolling averages.
- Train a Linear Regression model.
- Compare actual and predicted temperatures.
- Evaluate model performance using MAE and RMSE.
- Deploy the application using Streamlit.
.


---


---

## 📊 DATASET DESCRIPTION

The project uses historical daily weather data for Delhi, India.

**Selected City:** Delhi

**Dataset Type:** Historical Weather Dataset

### Dataset Features

- Date
- Mean Temperature
- Maximum Temperature
- Minimum Temperature
- Relative Humidity
- Precipitation
- Wind Speed

The dataset was cleaned and preprocessed before applying machine learning techniques.


---

## 🛠️ TECHNOLOGIES AND TOOLS USED

| Technology | Purpose |
|:---|:---|
| Python | Programming Language |
| Google Colab | Development Environment |
| Pandas | Data Cleaning |
| NumPy | Numerical Operations |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Visualization |
| Scikit-learn | Machine Learning |
| Joblib | Model Saving |
| Streamlit | Web Application |
| GitHub | Version Control |


---

## ⚙️ PROJECT WORKFLOW

**STEP 1:** Data Collection

**STEP 2:** Data Cleaning and Preprocessing

**STEP 3:** Exploratory Data Analysis (EDA)

**STEP 4:** Trend and Seasonality Analysis

**STEP 5:** Anomaly Detection

**STEP 6:** Feature Engineering

**STEP 7:** Model Training

**STEP 8:** Model Evaluation

**STEP 9:** Temperature Prediction

**STEP 10:** Streamlit Deployment



---

## 🤖 MACHINE LEARNING MODEL

This project uses Machine Learning techniques to forecast the next day's average temperature in Delhi.

### MODEL 1: BASELINE MODEL

- Uses the previous day's temperature to predict the next day's temperature.
- Provides a basic reference for model comparison.

### MODEL 2: LINEAR REGRESSION

- Uses historical temperature features.
- Learns relationships between input features and future temperature.
- Predicts the next day's average temperature.

### FEATURES USED

- Lag 1: Previous day's temperature.
- Lag 7: Temperature from seven days before the forecast date.
- Rolling Mean 7: Average temperature over the previous seven days.



---

## 📈 MODEL EVALUATION

The models are evaluated using the following performance metrics:

### 1. MEAN ABSOLUTE ERROR (MAE)

Measures the average absolute difference between actual and predicted temperatures.

### 2. ROOT MEAN SQUARED ERROR (RMSE)

Measures prediction errors while giving greater importance to larger errors.

**Model Comparison:**

The Baseline Model and Linear Regression Model are compared using MAE and RMSE.

A lower MAE and RMSE indicate better prediction performance.




---

## 📁 PROJECT STRUCTURE

```text
Weather-Forecasting/
│
├── app.py
├── Delhi_Weather_Model.pkl
├── Delhi_Weather_Cleaned.csv
├── requirements.txt
└── README.md
```



---

## ⚙️ INSTALLATION AND SETUP

Follow these steps to run the project on your local system.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Weather-Forecasting
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```



---

## 🚀 DEPLOYMENT

The project is deployed using **Streamlit Community Cloud**.

### Deployment Steps

1. Upload the project files to a GitHub repository.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using your GitHub account.
4. Select the project repository.
5. Choose `app.py` as the main application file.
6. Click **Deploy**.

After deployment, Streamlit generates a public URL through which users can access the weather forecasting application.



---

## 🔮 FUTURE IMPROVEMENTS

The project can be improved further by implementing the following features:

- Integrating a real-time weather API.
- Using advanced forecasting models such as ARIMA and Prophet.
- Forecasting temperature for multiple future days.
- Adding humidity, rainfall, and wind speed predictions.
- Improving model accuracy with additional historical data.
- Creating interactive weather visualizations.



---

## 🎓 CONCLUSION

This project demonstrates the use of **Time Series Analysis and Machine Learning** for weather forecasting in Delhi.

Historical weather data was collected, cleaned, analyzed, and used to develop a Linear Regression model for next-day temperature prediction.

The project also demonstrates how a machine learning model can be integrated into a **Streamlit web application** and deployed online.

Overall, this project provides practical experience in data preprocessing, exploratory data analysis, feature engineering, machine learning, and web application deployment.
