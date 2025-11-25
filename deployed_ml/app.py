import pickle
from fastapi import FastAPI
import pandas as pd
from deployed_ml.user_input import UserInput
from fastapi.responses import JSONResponse

with open('./deployed_ml/model.pkl', 'rb') as f:
    model = pickle.load(f)
app = FastAPI()

@app.post('/predict')
def predict_premium(data: UserInput):
    input_df = pd.DataFrame([{
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }])
    
    prediction = model.predict(input_df)[0]
    
    return JSONResponse(status_code=200, content={'response':{'predicted_category': prediction}})