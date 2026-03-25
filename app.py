from flask import Flask, request, jsonify
import joblib
import pandas as pd
import os

app = Flask(__name__)

model_path = 'model.pkl'
if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    model = None

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        data = request.get_json()
        features = ['nb_mots', 'nb_pieces_jointes', 'client_premium', 'incident_production', 'heure_ouvree']
        input_data = {feat: data[feat] for feat in features}
        df = pd.DataFrame([input_data])
        
        prediction = model.predict(df)[0]
        
        return jsonify({
            'urgent_prediction': int(prediction),
            'status': 'success'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
