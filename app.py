from flask import Flask, render_template, request
import pickle
import numpy as np
import sqlite3

app = Flask(__name__)
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    conn = sqlite3.connect('prices.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM predictions ORDER BY id DESC")
    records = cursor.fetchall()
    conn.close()
    return render_template('index.html', records=records)

@app.route('/predict', methods=['POST'])
def predict():
    area = float(request.form['area'])
    bedrooms = int(request.form['bedrooms'])
    bathrooms = int(request.form['bathrooms'])
    age = int(request.form['age'])
    garage = int(request.form['garage'])

    features = np.array([[area, bedrooms, bathrooms, age, garage]])
    prediction = model.predict(features)[0]

    # Property Category
    if prediction < 2000000:
        category = "Budget House"
    elif prediction < 5000000:
        category = "Premium House"
    else:
        category = "Luxury House"

    conn = sqlite3.connect('prices.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO predictions (area, bedrooms, bathrooms, age, garage, predicted_price) VALUES (?, ?, ?, ?, ?, ?)",
        (area, bedrooms, bathrooms, age, garage, float(prediction))
    )

    conn.commit()

    cursor.execute("SELECT * FROM predictions ORDER BY id DESC")
    records = cursor.fetchall()
    conn.close()

    formatted_prediction = "₹{:,.2f}".format(float(prediction))

    return render_template(
        'index.html',
        prediction=formatted_prediction,
        category=category,
        records=records
    )

if __name__ == '__main__':
    app.run(debug=True)