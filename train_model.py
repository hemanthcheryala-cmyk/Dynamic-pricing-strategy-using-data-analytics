import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import r2_score


# Load dataset
data = pd.read_csv('houseprice.csv')

# Select columns
X = data[['area', 'bedrooms', 'bathrooms', 'age', 'garage']]
y = data['price']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = GradientBoostingRegressor(random_state=42)
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open('model.pkl', 'wb'))

print("model.pkl created successfully")
# Predict on test data
y_pred = model.predict(X_test)

# Accuracy score
score = r2_score(y_test, y_pred)

print("Accuracy:", score)