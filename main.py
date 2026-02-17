from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np

app = FastAPI()

# ======================
# CORS FIX (VERY IMPORTANT)
# ======================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load ML model
model = joblib.load("failure_model.pkl")

# Digital Twin memory
twin_state = {}

# ----------------------
# Receive machine data
# ----------------------
@app.post("/machine-signal")
def receive_signal(data: dict):

    twin_state.update(data)

    features = np.array([[  
        data["Type"],
        data["Air_temp"],
        data["Process_temp"],
        data["RPM"],
        data["Torque"],
        data["Tool_wear"]
    ]])

    prob = model.predict_proba(features)[0][1]

    twin_state["risk"] = float(prob)

    return {
        "status": "received",
        "failure_probability": float(prob)
    }

# ----------------------
# Dashboard reads this
# ----------------------
@app.get("/prediction")
def prediction():
    return {
        "risk": twin_state.get("risk", 0)
    }

# ----------------------
# Digital Twin State
# ----------------------
@app.get("/twin-state")
def state():
    return twin_state

# ----------------------
# Optimization Logic
# ----------------------
@app.get("/optimization")
def optimize():
    if twin_state.get("risk", 0) > 0.7:
        return {"action": "Schedule maintenance"}
    return {"action": "Normal operation"}
