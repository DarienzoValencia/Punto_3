# from fastapi import FastAPI
# import joblib
# from schemas import InputData, OutputData
# import pandas as pd

# # Cargar pipeline entrenado (modelo + encoder + scaler)
# modelo = joblib.load("model/classification_model.pkl")

# app = FastAPI(title="API de Clasificación de Demand")

# @app.get("/")
# def root():
#     return {"message": "API funcionando correctamente"}

# @app.post("/predict", response_model=OutputData)
# def predict(data: InputData):
#     # Convertir JSON a DataFrame
#     df_input = pd.DataFrame([data.dict()])
    
#     # Predecir usando el pipeline completo
#     pred = modelo.predict(df_input)[0]
    
#     return {"Demand": str(pred)}


# from fastapi import FastAPI
# from pydantic import BaseModel
# import joblib
# import pandas as pd

# # -------------------------------
# # MODELOS DE DATOS (antes en schemas.py)
# # -------------------------------
# class InputData(BaseModel):
#     SeniorCity: str
#     Partner: str
#     Dependents: str
#     Service1: str
#     Service2: str
#     Security: str
#     OnlineBackup: str
#     DeviceProtection: str
#     TechSupport: str
#     Contract: str
#     PaperlessBilling: str
#     PaymentMethod: str
#     Charges: float

# class OutputData(BaseModel):
#     Demand: str

# # -------------------------------
# # INICIALIZAR API Y MODELO
# # -------------------------------
# app = FastAPI()
# modelo = joblib.load(r"C:\Users\Darienzo\Documents\PruebaArgos\punto_3\model\classification_model.pkl")  # Ruta a tu modelo exportado

# # -------------------------------
# # RUTAS
# # -------------------------------
# @app.post("/predict", response_model=OutputData)
# def predict(input_data: InputData):
#     # Convertir input a DataFrame
#     df = pd.DataFrame([input_data.dict()])
#     # Predecir
#     pred = modelo.predict(df)
#     # Retornar respuesta
#     return OutputData(Demand=str(pred[0]))



from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

# -------------------------------
# MODELOS DE DATOS
# -------------------------------
class InputData(BaseModel):
    SeniorCity: int
    Partner: str
    Dependents: str
    Service1: str
    Service2: str
    Security: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    Charges: float
    Demand: float

class OutputData(BaseModel):
    Class: str

# -------------------------------
# INICIALIZAR API Y MODELO
# -------------------------------
app = FastAPI(title="API de Predicción de Demand")
modelo = joblib.load(r"model\classification_model.pkl") 
label = joblib.load(r"model\label_encoder.pkl")

# -------------------------------
# RUTAS
# -------------------------------
@app.get("/")
def root():
    return {"message": "API funcionando correctamente"}

@app.post("/predict", response_model=OutputData)
def predict(input_data: InputData):
    # Convertir input a DataFrame
    df = pd.DataFrame([input_data.dict()])
    # Predecir
    print('*'*100)
    pred = modelo.predict(df)
    print(pred)
    print('*'*100)

    pred_label =label.inverse_transform(pred)
    # Retornar respuesta
    return OutputData(Class=str(pred_label[0]))

