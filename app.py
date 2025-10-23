
from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)
model = joblib.load('flood_model.pkl')

@app.route('/predict', methods=['GET'])
def predict():
    rainfall = float(request.args.get('rainfall'))
    river_level = float(request.args.get('river_level'))
    risk = model.predict([[rainfall, river_level]])[0]
    return jsonify({'flood_risk': risk})

if __name__ == '__main__':
    app.run(debug=True)
