import pickle
from fastapi import FastAPI
import numpy as np

app = FastAPI()

#Load saved model and scaler
model = pickle.load(open('diabetes_model.pkl', 'rb'))
sc = pickle.load(open('scaler.pkl', 'rb'))

def predict_diabetes(data):
    d = np.array(data)
    std_d = sc.transform(d.reshape(1, -1))
    prediction = model.predict(std_d)

    if prediction[0] == 0:
        return "The person is NOT diabetic"
    else:
        return "The person IS diabetic"
    
@app.get("/predict")
@app.post("/predict")
def predict_api(Pregnancy: int, Glucose: int, BloodPresssure: int, SkinThickness: int,
                Insulin: int, BMI: float, DiabetesPedigreeFunction: float, Age: int):

    input_data = [Pregnancy, Glucose, BloodPresssure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]
    result = predict_diabetes(input_data)
    return {"result": result}