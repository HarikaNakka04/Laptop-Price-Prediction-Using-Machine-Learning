
import gradio as gr
import pandas as pd
import joblib
import os

# Get the project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load the trained model
model_path = os.path.join(BASE_DIR, "models", "best_model.pkl")

if not os.path.exists(model_path):
    raise FileNotFoundError(
        "Model file not found! Please save best_model.pkl "
        "inside the models folder."
    )

model = joblib.load(model_path)


# Prediction function
def predict_price(
    Processor_Speed,
    RAM_Size,
    Storage_Capacity,
    Screen_Size,
    Weight
):

    # Validate inputs
    values = [
        Processor_Speed,
        RAM_Size,
        Storage_Capacity,
        Screen_Size,
        Weight
    ]

    if any(value is None or value <= 0 for value in values):
        return "Please enter valid positive values for all features."

    # Create input DataFrame
    input_data = pd.DataFrame({
        'Processor_Speed': [Processor_Speed],
        'RAM_Size': [RAM_Size],
        'Storage_Capacity': [Storage_Capacity],
        'Screen_Size': [Screen_Size],
        'Weight': [Weight]
    })

    # Predict laptop price
    prediction = model.predict(input_data)

    return f"Estimated Laptop Price: {prediction[0]:,.2f}"


# Create Gradio application
app = gr.Interface(
    fn=predict_price,

    inputs=[
        gr.Number(label="Processor Speed (GHz)", value=3.5),
        gr.Number(label="RAM Size (GB)", value=16),
        gr.Number(label="Storage Capacity (GB)", value=512),
        gr.Number(label="Screen Size (inches)", value=15.6),
        gr.Number(label="Weight (kg)", value=1.8)
    ],

    outputs=gr.Textbox(label="Predicted Laptop Price"),

    title="Laptop Price Prediction System",

    description="""
    Predict laptop prices using Machine Learning.

    Enter the laptop hardware specifications
    and click Submit to get the estimated price.
    """,

    theme="soft"
)


# Launch application
if __name__ == "__main__":
    app.launch()
