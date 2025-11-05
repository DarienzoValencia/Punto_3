# API de Predicción de Class

Esta API permite predecir la variable **Class** a partir de características de clientes y servicios. Está construida con **FastAPI** y utiliza un **modelo entrenado en Python**.

---
```
## 1️⃣ Estructura del proyecto
├─ punto_3/
│
├─ model/
│ └─ classification_model.pkl # Modelo entrenado
│ └─ label_encoder.pkl # Modelo de etiquetas
│
├─ main.py # Código principal de la API
│
├─ requirements.txt # Dependencias
└─ README.md
```
## Requisitos

- Python 3.10 o superior
- pip

---
##  Instalación

1. Clonar el repositorio, crear entorno e instalar dependencias:

```bash
git clone https://github.com/DarienzoValencia/Punto_3.git

2. Ejecutar la API
**uvicorn main:app --reload**
La API estará disponible en: http://127.0.0.1:8000/

Swagger UI (para probar endpoints): http://127.0.0.1:8000/docs

3. Porbar la API
Endpoint: /predict (POST)
Try Out

Recibe un JSON con las características del cliente:

{
  "SeniorCity": 1,
  "Partner": "No",
  "Dependents": "No",
  "Service1": "No phone service",
  "Service2": "No",
  "Security": "Yes",
  "OnlineBackup": "No",
  "DeviceProtection": "No",
  "TechSupport": "No",
  "Contract": "Month-to-month",
  "PaperlessBilling": "Yes",
  "PaymentMethod": "Electronic check",
  "Charges": 29.85,
  "Demand": 29.85
}

Retorna:
{
  "Class": "Betha"
}

Ejemplo de uso en python:
***************
import requests

url = "http://127.0.0.1:8000/predict"
data = {
    "SeniorCity": 1,
    "Partner": "No",
    "Dependents": "No",
    "Service1": "No phone service",
    "Service2": "No",
    "Security": "Yes",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "Charges": 29.85,
    "Demand": 29.85
}

response = requests.post(url, json=data)
print(response.json())
***************
