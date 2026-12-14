# Car Price Prediction

## Project Description

Car Price Prediction is a machine learning web application that predicts the estimated Manufacturer's Suggested Retail Price (MSRP) of a car based on its specifications.

The application uses a Linear Regression model trained on car-related data to estimate prices. Users can enter vehicle details through a simple web interface and receive an estimated car price.

## Features

- Predicts car prices based on vehicle specifications.
- Simple and user-friendly web interface.
- Machine learning model using Linear Regression with regularization.
- Flask backend for handling predictions.
- Real-time price predictions without manually running the model.

## Technologies Used

- **Python** – Main programming language.
- **Flask** – Web application framework.
- **Pandas** – Data manipulation and processing.
- **NumPy** – Numerical computations.
- **HTML** – Web page structure.
- **CSS** – Frontend styling.
- **JavaScript** – Sending prediction requests.
- **Jupyter Notebook** – Model development and experimentation.

## Project Structure

```text
CarPricePrediction/
│
├── app.py
├── cpsm.ipynb
├── data.csv
├── model.bin
│
├── Templates/
│   └── index.html
│
└── static/
    ├── car.png
    └── style.css
```

## Input Features

The application uses the following car specifications:

- Car Manufacturer (Make)
- Manufacturing Year
- Engine Horsepower
- Engine Cylinders
- Highway MPG
- City MPG
- Number of Doors
- Popularity Score
- Fuel Type
- Transmission Type
- Driven Wheels
- Market Category
- Vehicle Size
- Vehicle Style

## Machine Learning Approach

The project uses Linear Regression with regularization to predict car prices.

The model includes:
- Data preprocessing and cleaning.
- Handling missing values.
- Feature engineering.
- Encoding categorical variables.
- Training and validation.
- Model evaluation using RMSE (Root Mean Squared Error).

The trained model is saved as `model.bin` and loaded by the Flask application for making predictions.

## Future Improvements

- Improve prediction accuracy through additional machine learning algorithms.
- Add more vehicle features.
- Improve the user interface.
- Deploy the application online.

## Disclaimer

This project is developed for educational purposes only. The predicted car prices are estimates based on the dataset and machine learning model and may not reflect actual market prices. The predictions should not be considered professional valuation or financial advice.