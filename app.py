"""Ford car price prediction Streamlit app for Session 21 AIML assignment."""

from __future__ import annotations

from pathlib import Path

import joblib  # Loads the saved machine learning model and preprocessing objects.
import pandas as pd  # Builds and prepares tabular input data for prediction.
import streamlit as st  # Creates the interactive web app interface.


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATHS = [BASE_DIR / "LR_model.pkl", BASE_DIR / "LR_ford_car.pkl"]
SCALER_PATH = BASE_DIR / "scaler.pkl"
COLUMNS_PATH = BASE_DIR / "columns.pkl"
NUMERIC_COLUMNS = ["year", "mileage", "tax", "mpg", "engineSize"]


@st.cache_resource
def load_prediction_objects():
    """Load model, scaler, and encoded training columns once for the app session."""
    model_path = next((path for path in MODEL_PATHS if path.exists()), None)
    if model_path is None:
        raise FileNotFoundError("Model file not found. Add LR_model.pkl to this folder.")

    model = joblib.load(model_path)
    scaler = joblib.load(SCALER_PATH)
    encoded_columns = joblib.load(COLUMNS_PATH)
    return model, scaler, list(encoded_columns)


def build_input_frame(
    model_name: str,
    year: int,
    mileage: int,
    tax: int,
    mpg: float,
    engine_size: float,
    transmission: str,
    fuel_type: str,
    prediction_scaler=None,
    prediction_columns=None,
) -> pd.DataFrame:
    """Create a one-row DataFrame and align it with the model training columns."""
    if prediction_scaler is None or prediction_columns is None:
        _, prediction_scaler, prediction_columns = load_prediction_objects()

    input_data = pd.DataFrame(
        [
            {
                "model": model_name.strip(),
                "year": year,
                "mileage": mileage,
                "tax": tax,
                "mpg": mpg,
                "engineSize": engine_size,
                "transmission": transmission,
                "fuelType": fuel_type,
            }
        ]
    )

    encoded_input = pd.get_dummies(input_data)
    encoded_input = encoded_input.reindex(columns=prediction_columns, fill_value=0)
    encoded_input[NUMERIC_COLUMNS] = prediction_scaler.transform(encoded_input[NUMERIC_COLUMNS])
    return encoded_input


# A centered page keeps the prediction form clean and easy to read.
st.set_page_config(
    page_title="Ford Car Price Predictor",
    layout="centered",
)

st.title("Ford Car Price Predictor")
st.write("Enter the car details below to predict its selling price.")

try:
    model, scaler, encoded_columns = load_prediction_objects()
except Exception as error:
    st.error(f"Unable to load prediction files: {error}")
    st.stop()

model_name = st.text_input("Car Model Name", value="Fiesta")

col1, col2 = st.columns(2)
with col1:
    year = st.number_input("Manufacturing Year", min_value=1990, max_value=2026, value=2018)
    tax = st.number_input("Road Tax", min_value=0, max_value=600, value=145)
    engine_size = st.number_input("Engine Size", min_value=0.0, max_value=6.0, value=1.0, step=0.1)

with col2:
    mileage = st.number_input("Mileage", min_value=0, max_value=300000, value=25000, step=1000)
    mpg = st.number_input("MPG", min_value=5.0, max_value=150.0, value=55.4, step=0.1)

# Selectbox widgets avoid spelling mistakes and keep category names consistent.
transmission = st.selectbox("Transmission", ["Manual", "Automatic", "Semi-Auto"])
fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "Hybrid", "Other", "Electric"])

predict_clicked = st.button("Predict Price")

if predict_clicked:
    try:
        prediction_input = build_input_frame(
            model_name,
            year,
            mileage,
            tax,
            mpg,
            engine_size,
            transmission,
            fuel_type,
            scaler,
            encoded_columns,
        )
        predicted_price = float(model.predict(prediction_input)[0])
        st.success(f"Predicted Selling Price: GBP {predicted_price:,.2f}")
    except Exception as error:
        st.error(f"Prediction failed. Please check the input values and model files. Details: {error}")
