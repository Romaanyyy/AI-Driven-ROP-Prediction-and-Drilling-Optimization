# AI-Driven ROP Prediction and Drilling Optimization

## Overview

This project presents an AI-driven system for Rate of Penetration (ROP) prediction and drilling parameter optimization in oil and gas drilling operations.

The system combines Machine Learning and optimization techniques to predict drilling performance and recommend optimal drilling parameters that improve efficiency, reduce drilling time, and support drilling engineers in decision-making.

---

## Problem Statement

Drilling operations face significant challenges in accurately predicting the Rate of Penetration (ROP). Traditional drilling practices rely heavily on engineer experience and empirical models, which often fail to capture the complex nonlinear relationships between drilling parameters and formation characteristics.

As a result, drilling performance may be suboptimal, leading to increased drilling time, higher operational costs, and inefficient resource utilization.

---

## Project Objectives

* Predict the Rate of Penetration (ROP) using Machine Learning.
* Analyze the impact of drilling parameters on drilling performance.
* Optimize drilling parameters to achieve better ROP values.
* Support drilling engineers with AI-driven recommendations.
* Improve operational efficiency and reduce drilling costs.

---

## Features

* ROP Prediction using Machine Learning.
* Drilling Parameter Optimization.
* Interactive Streamlit Dashboard.
* Data Visualization and Performance Monitoring.
* AI-Based Decision Support System.
* User-Friendly Interface for Engineers.

---

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-Learn
- XGBoost
- Plotly
- Joblib

---

## Machine Learning Pipeline

1. Data Collection
2. Data Preprocessing
3. Feature Selection
4. Model Training
5. Model Evaluation
6. ROP Prediction
7. Parameter Optimization
8. Results Visualization

---

## Models Evaluated

The following Machine Learning models were evaluated:

* Linear Regression
* Random Forest Regressor
* XGBoost Regressor
* Stacking Ensemble

---

## Final Selected Model

### XGBoost (Best Performing Model)

Performance Metrics:

* R² Score: 0.947
* RMSE: 0.782

The XGBoost model achieved the highest prediction accuracy and was selected as the final model for deployment.

---

## Dataset Information

* Dataset Size: 10,000 Records
* Dataset Type: Synthetic Drilling Dataset
* Purpose: Model Training, Testing, and Optimization

The dataset was designed to simulate realistic drilling conditions and can be replaced with real field data in future deployments.

---

## Input Features

The model utilizes the following drilling parameters:

* Depth
* WOB (Weight on Bit)
* RPM (Rotations Per Minute)
* Torque
* Flow Rate
* Standpipe Pressure
* Hookload
* Mud Weight
* Plastic Viscosity (PV)
* Yield Point (YP)
* Mud Temperature
* Bit Type
* Bit Size
* Hours on Bit
* Gamma Ray
* Density
* Resistivity
* Lithology
* Vibration X
* Vibration Y
* Vibration Z
* Stick Slip

---

## Output Results

The system generates:

### Predicted Output

* Predicted ROP

### Optimized Parameters

* RPM
* WOB
* Torque
* Flow Rate
* Mud Weight
* Standpipe Pressure

---

## Optimization Method

The project applies Random Search Optimization to identify drilling parameter combinations that maximize the predicted ROP while remaining within operational limits.

---

## Business Impact

This project helps:

* Reduce drilling time.
* Improve drilling efficiency.
* Support drilling engineers in selecting optimal parameters.
* Reduce operational costs.
* Improve drilling performance through AI-driven decision making.

---

## System Workflow

Historical Drilling Data → Data Preprocessing → Machine Learning Model → Predicted ROP → Optimization Algorithm → Optimal Drilling Parameters → Engineer Decision Support

---

## Project Structure

```text
AI-Driven-ROP-Prediction-and-Drilling-Optimization/

│
├── app(User interface).py
├── ROP_Prediction_Optimization.ipynb
├── drilling_data.xlsx
├── rop_model.pkl
├── features.pkl
└── README.md
```

---

## Screenshots

### Upload Interface

![Upload Interface](screenshots/upload_interface.png)

### AI Analysis Process

![AI Analysis Process](screenshots/analysis_process.png)


### Optimization Dashboard

![Optimization Dashboard](screenshots/optimization_ROP.png)


### Optimized Parameters Dashboard

![Optimized Parameters Dashboard](screenshots/Optimized_Parameters_Dashboard.png)

---

## How to Run

### Step 1

Open the project directory.

### Step 2

Run the application:

```bash
streamlit run app.py
```

### Step 3

Upload a drilling dataset (.xlsx).

### Step 4

Start the analysis process.

### Step 5

Review predicted ROP and optimized drilling parameters.

---

## Future Improvements

* Integration with real-time drilling data.
* Deployment in field operations.
* Advanced optimization techniques such as Genetic Algorithms.
* Cloud-based monitoring system.
* Real-time drilling recommendations.

---

## Author

**Romany Reda**

Computer Science – Artificial Intelligence

Arab Open University

AI & Machine Learning Enthusiast
