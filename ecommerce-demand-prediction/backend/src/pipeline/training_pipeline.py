from src.data.data_loader import load_data
from src.data.preprocessing import preprocess
from src.features.feature_engineering import create_features
from src.config.settings import DATA_PATH, MODEL_PATH
from models.train import train_model

def run_training():
    df = load_data(DATA_PATH)
    df = preprocess(df)
    df = create_features(df)

    X = df[['price', 'discount', 'day_of_week', 'is_weekend']]
    y = df['sales']

    train_model(X, y, MODEL_PATH)