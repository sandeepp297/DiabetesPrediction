# 🩺 Diabetes Risk Prediction using Machine Learning

A Flask web application that predicts the risk of diabetes from 16 patient inputs (age, gender and 14 common symptoms) using a **Logistic Regression** model built with scikit-learn.

> ⚠️ **Disclaimer:** This project is for educational purposes only. It is a screening demo, **not** a medical diagnosis. Please consult a qualified doctor for any health concerns.

---

## ✨ Features

- Interactive web form with 16 input fields
- Instant prediction (**Positive / Negative**) with a **probability percentage**
- Client-side validation (JavaScript) and server-side validation (Flask)
- Preprocessing pipeline saved and reused, so the web app transforms input exactly as during training
- Clean, responsive UI built with HTML, CSS and JavaScript
- Full model-building workflow documented in a Jupyter Notebook

---

## 🛠️ Tech Stack

| Area | Tools |
|------|-------|
| Language | Python |
| Data processing | Pandas, NumPy |
| Machine learning | scikit-learn (Logistic Regression, OneHotEncoder, StandardScaler) |
| Visualization | Matplotlib |
| Model persistence | joblib |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Version control | Git, GitHub |

---

## 📂 Project Structure

```
DiabetesPrediction/
│
├── dataset/
│   └── diabetes_risk_prediction_dataset.csv   # Raw dataset (520 records)
│
├── models/
│   └── diabetes_model.pkl                     # Saved model, encoder, scaler and column info
│
├── static/
│   ├── css/style.css                          # Styling
│   └── js/script.js                           # Form validation and scrolling behaviour
│
├── templates/
│   └── index.html                             # Web page
│
├── app.py                                     # Flask application
├── DiabetesPredictionModel.ipynb              # Data analysis and model training notebook
├── requirements.txt                           # Python dependencies
└── README.md
```

---

## 📊 Dataset

- **Records:** 520 patients, 16 input features + 1 target (`class`)
- **Features:** Age, Gender, Polyuria, Polydipsia, Sudden weight loss, Weakness, Polyphagia, Genital thrush, Visual blurring, Itching, Irritability, Delayed healing, Partial paresis, Muscle stiffness, Alopecia, Obesity
- **Target:** `Positive` or `Negative`
- **Missing values:** None
- **Duplicates:** 269 duplicate rows found and removed, leaving **251 unique records** (173 Positive, 78 Negative)

---

## 🔬 Methodology

1. **Data cleaning**: removed duplicate rows and standardised column names (lowercase, underscores).
2. **Exploratory analysis**: checked missing values, class distribution and data types.
3. **Train/test split**: 80% training (200 samples) and 20% testing (51 samples), stratified by class (`random_state=42`).
4. **Preprocessing** (fitted on training data only to avoid data leakage):
   - `OneHotEncoder` for the 15 categorical columns
   - `StandardScaler` for `age`
5. **Model training**: `LogisticRegression(max_iter=1000)`.
6. **Evaluation**: accuracy, confusion matrix, precision, recall and F1-score.
7. **Deployment**: model, encoder, scaler and column names saved together in a single `.pkl` file and loaded by the Flask app.

---

## 📈 Results

| Metric | Value |
|--------|-------|
| Accuracy | **82.35%** |
| Precision (Positive) | 0.93 |
| Recall (Positive) | 0.80 |
| F1-score (Positive) | 0.86 |

**Confusion matrix (test set, 51 samples):**

|  | Predicted Negative | Predicted Positive |
|--|:--:|:--:|
| **Actual Negative** | 14 | 2 |
| **Actual Positive** | 7 | 28 |

> 📝 The test set is small (51 samples), so these numbers are an estimate. Future work includes cross-validation and comparing more models.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/sandeepp297/DiabetesPrediction.git
cd DiabetesPrediction

# 2. (Optional) Create and activate a virtual environment
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

Then open your browser and go to **http://127.0.0.1:5000**

### Explore the notebook (optional)

```bash
pip install jupyter matplotlib
jupyter notebook DiabetesPredictionModel.ipynb
```

---

## 🧪 How to Use

1. Enter the patient's age and select gender.
2. Answer **Yes / No** for each symptom.
3. Click **Predict**.
4. View the predicted result and probability score.
5. Use the **Edit** button to change answers and predict again.

---

## 🔮 Future Improvements

- Compare with Random Forest, XGBoost and SVM
- Add 5-fold cross-validation and hyperparameter tuning
- Show feature importance / model explanation for each prediction
- Deploy online (Render / Hugging Face Spaces)
- Collect a larger, more diverse dataset

---

## 👤 Author

**Sandeep**
GitHub: [@sandeepp297](https://github.com/sandeepp297)

---

## 📄 License

This project is open source and available for educational use.
