from sklearn.linear_model import LinearRegression
import joblib

def train_model(x,y,model_path):
    model = LinearRegression()
    model.fit(x,y)
    joblib.dump(model, model_path)