import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# sample data
data = {
    "area": [1000, 1500, 2000, 2500],
    "bedrooms": [2, 3, 3, 4],
    "price": [3, 4.5, 6, 8]
}

df = pd.DataFrame(data)

X = df[["area", "bedrooms"]]
Y = df["price"]

model = LinearRegression()
model.fit(X, Y)

# save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained & saved!.")