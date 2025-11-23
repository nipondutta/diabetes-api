# Diabetes Prediction API (FastAPI)

This is a Machine Learning API that predicts whether a person is diabetic based on 
8 medical input parameters. The backend is powered by FastAPI and uses a trained 
scikit-learn model saved as classifier.pkl and scaler.pkl.

---

## 🚀 Features
- FastAPI backend
- Swagger UI documentation
- ML model for diabetes prediction
- Accepts 8 input parameters
- Easy to deploy on Render, Railway, Deta, or any VPS

---

## 📌 How to Run Locally

### 1. Install dependencies
-pip install -r requirements.txt

### 2. Run the API
-uvicorn main:app --reload

### 3. Open browser
- Local API: http://127.0.0.1:8000/predict
- Swagger UI: http://127.0.0.1:8000/docs

---

## 🌐 Deploy on Render (FREE)

### Steps:
1. Upload these files to GitHub:
   - main.py  
   - requirements.txt  
   - classifier.pkl  
   - scaler.pkl  
   - README.md  
   - .gitignore  
2. Go to https://render.com
3. Create New → Web Service → Connect repo
4. Set **Start Command**:
-uvicorn main:app --host 0.0.0.0 --port 10000
5. Deploy

You will get a public API URL like:
-https://your-app-name.onrender.com/predict

---

## ✔ Example API Call
-POST https://your-app-url/predict?preg=2&glucose=120&bp=70&skin=20&insulin=80&bmi=25&dpf=0.3&age=35

Response:
{
"result": "The person is NOT diabetic"
}