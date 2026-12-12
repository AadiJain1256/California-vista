# California Vista 🏡
### California House Price Prediction

California Vista is an end-to-end Machine Learning project that predicts median house values in California using demographic, geographic, and housing-related features.

The project covers the complete ML workflow, including exploratory data analysis, preprocessing, model comparison, hyperparameter tuning, evaluation, and deployment through Streamlit.

## 🚀 Live Demo

**Try the application:**  
https://california-vista-house-price-prediction-aj.streamlit.app/

## 📌 Project Overview

The objective is to estimate California house prices based on features such as:

- Longitude and latitude
- Housing median age
- Total rooms and bedrooms
- Population
- Households
- Median income
- Ocean proximity

The application allows users to enter housing characteristics and receive a predicted median house value.

## 🛠️ Technology Stack

- **Language:** Python
- **Data Processing:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Model Optimization:** RandomizedSearchCV
- **Model Persistence:** Joblib
- **Web Application:** Streamlit
- **Deployment:** Streamlit Community Cloud
- **Model Hosting:** GitHub Releases

## ⚙️ Machine Learning Workflow

### 1. Exploratory Data Analysis

- Examined dataset structure and distributions.
- Investigated relationships between housing features and median house values.
- Analyzed correlations and geographic patterns.

### 2. Data Preprocessing

- Handled missing numerical values using median imputation.
- Handled missing categorical values using most-frequent imputation.
- Applied One-Hot Encoding to categorical features.
- Used ColumnTransformer and Scikit-learn Pipelines.

### 3. Model Comparison

Evaluated multiple regression algorithms using 5-fold cross-validation.

| Model | Mean CV MAE |
|---|---:|
| Dummy Regressor | $88,601.20 |
| Linear Regression | $49,664.68 |
| Decision Tree | $44,496.29 |
| Random Forest | $32,212.27 |

Random Forest achieved the lowest MAE among the initial model comparisons.

### 4. Hyperparameter Tuning

Used RandomizedSearchCV to optimize the Random Forest model.

Best parameters:

- `n_estimators`: 300
- `max_depth`: None
- `min_samples_split`: 2
- `min_samples_leaf`: 2

### 5. Final Model Evaluation

| Metric | Result |
|---|---:|
| Best Cross-Validation MAE | $31,994.72 |
| Test MAE | $31,462.15 |
| Test RMSE | $48,758.84 |

**MAE** represents the average absolute prediction error, while **RMSE** penalizes larger errors more heavily.

## 📊 Model Analysis

Additional analysis included:

- Residual distribution and residual plots.
- Prediction errors across different house-price ranges.
- Comparison of capped and uncapped house-value observations.
- Investigation of the dataset's $500,001 upper price cap.

## 🏗️ Deployment Architecture

The trained model is serialized using Joblib and hosted as a GitHub Release asset because its size exceeds GitHub's regular file upload limit.

The Streamlit application:

1. Checks whether the model file is available locally.
2. Downloads the model from GitHub Releases when necessary.
3. Loads and caches the trained model.
4. Uses the model to generate predictions from user inputs.

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/AadiJain1256/California-vista.git
cd California-vista
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS/Linux**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## ⚠️ Dataset Limitation

The California Housing dataset contains house values capped at $500,001.

Consequently, predictions for properties at the higher end of the market may be affected by this limitation. The model should be treated as an educational estimation tool rather than a source of actual property valuations.

## 🔮 Future Improvements

- Improve prediction accuracy for high-value properties.
- Explore additional feature engineering techniques.
- Investigate alternative regression algorithms.
- Improve model monitoring and deployment reliability.

## 👨‍💻 Author

**Aadi Jain**

- GitHub: [AadiJain1256](https://github.com/AadiJain1256)

---

*California Vista — Turning housing data into meaningful price estimates.*
