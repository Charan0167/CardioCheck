

# from flask import Flask, render_template, request
# import joblib
# import pandas as pd

# app = Flask(__name__)

# # Load saved files
# model = joblib.load("LR_heart.pkl")
# columns = joblib.load("columns.pkl")
# scaler = joblib.load("scaler.pkl")


# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/predict", methods=["POST"])
# def predict():

#     # Collect numerical inputs
#     data = {
#         "Age": float(request.form["Age"]),
#         "RestingBP": float(request.form["RestingBP"]),
#         "Cholesterol": float(request.form["Cholesterol"]),
#         "FastingBS": int(request.form["FastingBS"]),
#         "MaxHR": float(request.form["MaxHR"]),
#         "Oldpeak": float(request.form["Oldpeak"]),

#         # Collect categorical inputs
#         "Sex": request.form["Sex"],
#         "ChestPainType": request.form["ChestPainType"],
#         "RestingECG": request.form["RestingECG"],
#         "ExerciseAngina": request.form["ExerciseAngina"],
#         "ST_Slope": request.form["ST_Slope"]
#     }

#     # Convert input into a DataFrame
#     input_df = pd.DataFrame([data])

#     # Convert categorical values into dummy columns
#     # input_df = pd.get_dummies(input_df, drop_first=True)
#     input_df = pd.get_dummies(input_df)

   
#     # Match the training columns and their order
#     input_df = input_df.reindex(columns=columns, fill_value=0)

#     # Apply the saved scaler
#     input_scaled = scaler.transform(input_df)

#     # Predict
#     prediction = model.predict(input_scaled)[0]

#     # Display result
#     if prediction == 1:
#         result = "Heart Disease Detected"
#     else:
#         result = "No Heart Disease Detected"

#     return render_template("index.html", prediction=result)


# if __name__ == "__main__":
#     app.run(debug=True)


from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model and preprocessing files
model = joblib.load("LR_heart.pkl")
columns = joblib.load("columns.pkl")
scaler = joblib.load("scaler.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = {
        "Age": float(request.form["Age"]),
        "RestingBP": float(request.form["RestingBP"]),
        "Cholesterol": float(request.form["Cholesterol"]),
        "FastingBS": int(request.form["FastingBS"]),
        "MaxHR": float(request.form["MaxHR"]),
        "Oldpeak": float(request.form["Oldpeak"]),

        "Sex": request.form["Sex"],
        "ChestPainType": request.form["ChestPainType"],
        "RestingECG": request.form["RestingECG"],
        "ExerciseAngina": request.form["ExerciseAngina"],
        "ST_Slope": request.form["ST_Slope"]
    }

    # Convert user input into a DataFrame
    input_df = pd.DataFrame([data])

    # Encode categorical features
    input_df = pd.get_dummies(input_df)

    # Match training feature names and order
    input_df = input_df.reindex(
        columns=columns,
        fill_value=0
    )

    # Apply the same scaler used during training
    input_scaled = scaler.transform(input_df)

    # Generate prediction
    prediction = int(model.predict(input_scaled)[0])

    if prediction == 1:
        result = "Heart Disease Predicted"
        result_class = "positive"
        result_message = (
            "The model predicted class 1. "
            "This is not a medical diagnosis."
        )
    else:
        result = "No Heart Disease Predicted"
        result_class = "negative"
        result_message = (
            "The model predicted class 0. "
            "This does not rule out heart disease."
        )

    return render_template(
        "index.html",
        prediction=result,
        result_class=result_class,
        result_message=result_message
    )


if __name__ == "__main__":
    app.run(debug=True)
