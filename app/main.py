from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import HouseFeatures, PredictionResponse
from app.predictor import predict_price

app = FastAPI(
    title="HomeValue Predictor API",
    version="1.0"
)

# ✅ Fix CORS — allow your React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",   # React default
        "http://localhost:5173",   # Vite default
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "HomeValue API is running"}

@app.post("/predict", response_model=PredictionResponse)
def predict(data: HouseFeatures):
    price = predict_price(data.dict())
    return {"predicted_price_LKR": price}