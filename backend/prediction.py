
import joblib
import pandas as pd

MODEL_PATH = "models/model.pkl"

model = joblib.load(MODEL_PATH)


def predict_student_mark(studytime, failures, absences, g1, g2):

    input_data = pd.DataFrame([{
        "studytime": studytime,
        "failures": failures,
        "absences": absences,
        "G1": g1 / 5,
        "G2": g2 / 5
    }])

    prediction = model.predict(input_data)[0] * 5

    prediction = max(0, min(100, prediction))

    return round(float(prediction), 2)
