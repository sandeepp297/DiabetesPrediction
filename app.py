# app.py

# SECTION 1: IMPORT REQUIRED LIBRARIES

from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from flask import Flask, render_template, request


# SECTION 2: INITIALIZE FLASK APPLICATION

app = Flask(__name__)

# Get the current project folder location
BASE_DIR = Path(__file__).resolve().parent

# Define the saved machine learning model location
MODEL_PATH = BASE_DIR / "models" / "diabetes_model.pkl"


# SECTION 3: LOAD TRAINED MODEL AND PREPROCESSING OBJECTS

# Load the saved dictionary containing model, encoder and scaler
model_data = joblib.load(MODEL_PATH)

# Extract the trained Logistic Regression model
model = model_data["model"]

# Extract the fitted OneHotEncoder
encoder = model_data["encoder"]

# Extract the fitted StandardScaler
scaler = model_data["scaler"]

# Extract categorical and numerical column names
cat_cols = model_data["cat_cols"]
num_cols = model_data["num_cols"]


# SECTION 4: DEFINE INPUT FEATURES

# These are the 16 input fields used in the diabetes dataset.
# Their names must match the columns used during model training.

FEATURES = [
    "gender",
    "age",
    "polyuria",
    "polydipsia",
    "sudden_weight_loss",
    "weakness",
    "polyphagia",
    "genital_thrush",
    "visual_blurring",
    "itching",
    "irritability",
    "delayed_healing",
    "partial_paresis",
    "muscle_stiffness",
    "alopecia",
    "obesity"
]


# SECTION 5: CREATE HOME PAGE AND HANDLE PREDICTIONS

@app.route("/", methods=["GET", "POST"])
def home():

    # Store prediction, error and submitted form values
    prediction = None
    probability = None
    error = None
    form_data = {}

    # Check whether the user submitted the form
    if request.method == "POST":

        # Collect all submitted form values
        form_data = request.form.to_dict()

        try:

            # SECTION 6: COLLECT USER INPUT

            # Create a dictionary containing the user's answers
            user_input = {
                "gender": request.form["gender"],
                "age": float(request.form["age"]),
                "polyuria": request.form["polyuria"],
                "polydipsia": request.form["polydipsia"],
                "sudden_weight_loss": request.form["sudden_weight_loss"],
                "weakness": request.form["weakness"],
                "polyphagia": request.form["polyphagia"],
                "genital_thrush": request.form["genital_thrush"],
                "visual_blurring": request.form["visual_blurring"],
                "itching": request.form["itching"],
                "irritability": request.form["irritability"],
                "delayed_healing": request.form["delayed_healing"],
                "partial_paresis": request.form["partial_paresis"],
                "muscle_stiffness": request.form["muscle_stiffness"],
                "alopecia": request.form["alopecia"],
                "obesity": request.form["obesity"]
            }

            # Check that age is valid
            if user_input["age"] <= 0 or user_input["age"] > 120:
                raise ValueError("Please enter a valid age between 1 and 120.")

            # Create a DataFrame using the user's input
            input_df = pd.DataFrame([user_input])[FEATURES]


            # SECTION 7: ENCODE CATEGORICAL INPUT DATA

            # Convert categorical columns into numerical values
            # Use the encoder already fitted during model training

            input_encoded = encoder.transform(input_df[cat_cols])


            # SECTION 8: SCALE NUMERICAL INPUT DATA

            # Scale numerical columns using the already fitted scaler

            input_scaled = scaler.transform(input_df[num_cols])


            # SECTION 9: COMBINE PROCESSED INPUT DATA

            # Combine encoded categorical data and scaled numerical data

            input_final = np.hstack((
                input_encoded,
                input_scaled
            ))


            # SECTION 10: MAKE DIABETES RISK PREDICTION

            # Predict the result using the trained model
            result = model.predict(input_final)[0]

            # Convert numerical prediction into readable output
            if result == 1:
                prediction = "Positive"
            else:
                prediction = "Negative"

            # Get model probability if available
            if hasattr(model, "predict_proba"):
                probability = round(
                    float(model.predict_proba(input_final)[0][1]) * 100,
                    2
                )

        except (ValueError, KeyError) as exc:

            # Display input-related errors
            error = f"Please check your input: {exc}"

        except Exception as exc:

            # Display other prediction errors
            error = f"Prediction error: {exc}"


    # SECTION 11: DISPLAY WEBSITE

    return render_template(
        "index.html",
        prediction=prediction,
        probability=probability,
        error=error,
        form_data=form_data
    )


# SECTION 12: RUN FLASK APPLICATION

if __name__ == "__main__":
    app.run(debug=True)