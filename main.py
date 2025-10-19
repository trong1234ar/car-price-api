import mlflow
from fastapi import FastAPI


from configs.config import load_config
from src.scripts.utils import set_up_mlflow, get_model_by_alias
from src.crawler.car_dto import Car


app = FastAPI(
    title="Old Car Price Prediction",
    description="API for predicting used car prices",
)
    # config = load_config()
    # client = set_up_mlflow(config)

    # pipeline = load_model(config["registry"]["registered_ml_pipeline_name"], "Production")

def load_model(model_registry_name, alias):
    model = get_model_by_alias(model_registry_name, alias)
    return model

@app.get("
def home():
    return {"message": "Welcome to Old Car Price Prediction API"}

@app.post("/predict")
def predict(car: Car):
    return {"message": "Predicting used car prices"}
    