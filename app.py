from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

with open('concrete_model.pkl', 'rb') as f:
    model, columns = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html', columns=columns)

@app.route('/predict', methods=['POST'])
def predict():
    values = [float(request.form[c]) for c in columns]
    row = pd.DataFrame([values], columns=columns)
    strength = model.predict(row)[0]
    result = str(round(float(strength), 1)) + " MPa"
    return render_template('index.html', columns=columns, result=result)

if __name__ == '__main__':
    app.run(debug=True, port=5001)