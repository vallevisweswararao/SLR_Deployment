📊 Simple Linear Regression – Salary Prediction

🚀 Project Overview

This project demonstrates the implementation and deployment of a Simple Linear Regression Machine Learning Model using Python and Flask.

The model predicts an employee’s salary based on their years of experience. It uses a trained Machine Learning model saved as a Pickle file and integrates it with a Flask web application to provide salary predictions through a user-friendly interface.

The application is designed to demonstrate the complete Machine Learning deployment workflow, from model training to web application deployment.

🎯 Project Objectives

* Understand and implement Simple Linear Regression.
* Analyze the relationship between Years of Experience and Salary.
* Train a Machine Learning model using Scikit-learn.
* Save and load the trained model using Pickle.
* Develop a web application using Flask.
* Deploy the Machine Learning application using Render.

✨ Features

* Salary prediction based on years of experience.
* Pre-trained Machine Learning model.
* Flask-based web application.
* User-friendly HTML interface.
* Real-time predictions.
* Cloud deployment using Render.

🛠️ Technologies Used

Technology	Purpose
Python	Programming Language
NumPy	Numerical Computing
Pandas	Data Manipulation
Matplotlib	Data Visualization
Seaborn	Statistical Visualization
Scikit-learn	Machine Learning
Flask	Web Framework
HTML	Frontend Development
Pickle	Model Serialization
Git & GitHub	Version Control
Render	Cloud Deployment

📂 Project Structure

SLR_Deployment/
│
├── templates/
│   └── index.html
│
├── .python-version
├── app.py
├── SLR_main.py
├── SLR_main_Model.pkl
├── requirements.txt
├── Procfile
└── README.md

🧠 Machine Learning Algorithm

Simple Linear Regression

Simple Linear Regression is a supervised Machine Learning algorithm used to predict a continuous numerical value based on one independent variable.

Mathematical Equation

Y = mX + C

Where:

* Y = Predicted Salary
* X = Years of Experience
* m = Slope (Coefficient)
* C = Intercept

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/vallevisweswararao/SLR_Deployment.git

2. Navigate to the Project Directory

cd SLR_Deployment

3. Create a Virtual Environment

python -m venv .venv

4. Activate Virtual Environment

For macOS/Linux:

source .venv/bin/activate

For Windows:

.venv\Scripts\activate

5. Install Dependencies

pip install -r requirements.txt

6. Run the Application

python app.py

Open your browser and visit:

https://slr-deployment-7.onrender.com

☁️ Deployment on Render

This application is configured for deployment using Render.

Deployment Configuration

Configuration	Value
Runtime	Python 3
Python Version	3.11.11
Build Command	pip install -r requirements.txt
Start Command	gunicorn app:app

Deployment Steps

1. Push the project files to GitHub.
2. Create an account on Render.
3. Select New → Web Service.
4. Connect your GitHub repository.
5. Configure the build and start commands.
6. Click Deploy.
7. Access your application using the generated Render URL.

📈 Expected Output

The application accepts Years of Experience as input and predicts the corresponding Salary using the trained Simple Linear Regression model.

🔮 Future Enhancements

* Implement Multiple Linear Regression.
* Improve model performance through feature engineering.
* Add model evaluation metrics.
* Improve the user interface.
* Integrate additional Machine Learning algorithms.

👨‍💻 Author

VALLE VISWESWARARAO

* GitHub: vallevisweswararao
* College: MVGR College of Engineering
* Branch: Data Science

⸻

⭐ If you find this project useful, consider giving it a star!
