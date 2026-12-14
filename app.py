import pickle
import numpy as np
import pandas as pd
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)


with open('model.bin', 'rb') as f_in:
    w0, w, base, categories = pickle.load(f_in)


def prepareX(df):
    df = df.copy()
    features = base.copy()
    
    df['age'] = 2017 - df.year
    features.append('age')

    for v in [2, 3, 4]:
        df['num_doors_%s' % v] = (df.number_of_doors == v).astype('int')
        features.append('num_doors_%s' % v)

    for c, values in categories.items():
        for v in values:
            df['%s_%s' % (c, v)] = (df[c] == v).astype('int')
            features.append('%s_%s' % (c, v))
    
    df_num = df[features]
    df_num = df_num.fillna(0)
    X = df_num.values
    return X

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    car = request.get_json()
    

    for key, val in car.items():
        if isinstance(val, str):
            car[key] = val.lower().replace(' ', '_')
            

    df_small = pd.DataFrame([car])
    X_small = prepareX(df_small)
    y_pred = w0 + X_small.dot(w)
    y_pred = y_pred[0]
    price = float(np.expm1(y_pred))
    
    return jsonify({'predicted_msrp': round(price, 2)})

if __name__ == '__main__':
    app.run(debug=True)