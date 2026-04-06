import joblib
import pandas as pd

def predict(data:dict, model_path:str):
    model=joblib.load(model_path)
    df=pd.DataFrame([data])
    prediction=model.predict(df)
    return float(prediction[0])