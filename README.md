# 💰 Salary Prediction Web Application

A Machine Learning-based Salary Prediction Web Application developed using **Python, Scikit-Learn, Flask, HTML, CSS, and Bootstrap**. This project predicts an employee's salary based on years of experience using the **Simple Linear Regression (SLR)** algorithm.

---

## 📌 Project Overview

This project demonstrates the implementation of a Machine Learning model using Simple Linear Regression and deployment through a Flask web application.

Users can enter their years of experience through a web interface, and the trained model predicts the expected salary instantly.

---

## 🚀 Features

* Predict salary based on years of experience
* Simple Linear Regression model
* Interactive web interface using Flask
* Machine Learning model saved using Pickle
* Responsive and user-friendly design
* Real-time prediction results

---

## 🛠️ Technologies Used

### Programming Language

* Python

### Machine Learning

* Scikit-Learn
* NumPy
* Pandas

### Web Development

* Flask
* HTML5
* CSS3
* Bootstrap

### Model Serialization

* Pickle

---

## 📂 Project Structure

```text
SLR Project
│
├── app.py
├── main.py
├── Salary_Data.csv
├── SLR_MODEL.pkl
├── requirements.txt
│
├── templates
│   └── index.html
│
└── static
    └── css
        └── style.css
```

---

## 📊 Dataset

The project uses the Salary Dataset containing:

* YearsExperience
* Salary

Example:

| YearsExperience | Salary |
| --------------- | ------ |
| 1.1             | 39343  |
| 2.0             | 43525  |
| 3.2             | 54445  |
| 5.5             | 83088  |
| 10.5            | 122391 |

---

## 🤖 Machine Learning Model

### Algorithm Used

Simple Linear Regression

Formula:

Salary = m × Experience + c

Where:

* m = Slope
* c = Intercept

The model learns the relationship between Years of Experience and Salary.

---

## 📈 Model Evaluation

Metrics Used:

* R² Score
* Root Mean Squared Error (RMSE)

Training and testing datasets are created using Train-Test Split.

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Salary-Prediction-Project.git
```

### Move into Project Directory

```bash
cd Salary-Prediction-Project
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

### Step 1: Train Model

```bash
python main.py
```

This will generate:

```text
SLR_MODEL.pkl
```

### Step 2: Run Flask Application

```bash
python app.py
```

Open Browser:

```text
http://127.0.0.1:5000
```

---

## 📷 Application Workflow

1. User enters years of experience.
2. Flask receives the input.
3. Trained SLR model predicts salary.
4. Result is displayed on the webpage.

---

## 🎯 Sample Prediction

Input:

```text
15 Years Experience
```

Output:

```text
Predicted Salary: ₹1,67,000+
```

(Actual value depends on the trained model.)

---

## 📚 Learning Outcomes

Through this project, I learned:

* Data preprocessing using Pandas
* Machine Learning using Scikit-Learn
* Linear Regression Algorithm
* Model evaluation techniques
* Flask web development
* Pickle model serialization
* Frontend and backend integration

---

## 👩‍💻 Author

**Hemalatha Nakka**

 B.Tech Student (AI & DS)

Data Science | Machine Learning | NLP | Python Developer

---

## ⭐ Future Enhancements

* Multiple Linear Regression
* Salary prediction using multiple features
* Advanced UI/UX Design
* Cloud Deployment
* Database Integration
* User Authentication System

---

## 📄 License

This project is developed for educational and learning purposes.
