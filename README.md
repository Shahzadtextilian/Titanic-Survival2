# 🚢 Titanic Survival Prediction using Random Forest Classifier

A Machine Learning web application that predicts whether a passenger would have survived the Titanic disaster based on passenger information. The model is built using a **Random Forest Classifier** and deployed using **Streamlit**.

---

## 📌 Project Overview

This project demonstrates a complete end-to-end Machine Learning workflow:

* Data preprocessing
* Feature engineering
* Model training using Random Forest Classifier
* Model serialization with Pickle
* Interactive web application using Streamlit
* Cloud deployment

The application allows users to enter passenger details and instantly predicts whether the passenger would have survived.

---

## 📊 Dataset

The project uses the famous **Titanic Survival Dataset** from the Kaggle Machine Learning competition. The dataset contains demographic and travel information for passengers aboard the RMS Titanic and whether they survived the disaster.

### Features Used

* Passenger Class (Pclass)
* Gender (Sex)
* Age
* Number of Siblings/Spouses Aboard (SibSp)
* Number of Parents/Children Aboard (Parch)
* Fare
* Embarked Port

### Target Variable

* **Survived**

  * 0 = Did Not Survive
  * 1 = Survived

---

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Classifier

Random Forest is an ensemble learning algorithm that combines multiple decision trees to improve prediction accuracy while reducing overfitting.

### Why Random Forest?

* High prediction accuracy
* Handles nonlinear relationships
* Robust to noisy data
* Less prone to overfitting than a single decision tree

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Pickle

---

## 📁 Project Structure

```
Titanic-Survival2/
│
├── app.py                  # Streamlit application
├── random_forest.pkl       # Trained Random Forest model
├── requirements.txt
├── train.csv
├── README.md
└── assets/
```

---

## 🚀 Live Demo

Try the deployed application here:

**Streamlit App**

[Titanic Survival Predictor](https://titanic-survival2-djfta6cviw6ctvavp7f7d7.streamlit.app/?utm_source=chatgpt.com)

---

## 💻 GitHub Repository

Source code is available on GitHub:

[Titanic-Survival2 Repository](https://github.com/Shahzadtextilian/Titanic-Survival2.git?utm_source=chatgpt.com)

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Shahzadtextilian/Titanic-Survival2.git
```

Move into the project directory:

```bash
cd Titanic-Survival2
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

## 📈 Workflow

1. Load Titanic dataset
2. Clean missing values
3. Encode categorical variables
4. Split data into training and testing sets
5. Train Random Forest Classifier
6. Save trained model using Pickle
7. Build Streamlit interface
8. Deploy application online

---

## 🎯 Model Prediction

The application predicts one of two outcomes:

* ✅ Survived
* ❌ Did Not Survive

Prediction is based on the passenger information entered by the user.

---

## 📷 Application Features

* User-friendly interface
* Real-time prediction
* Fast response
* Cloud deployment using Streamlit
* Responsive layout

---

## 📚 Future Improvements

* Hyperparameter tuning
* Probability score for predictions
* Feature importance visualization
* Model comparison (Logistic Regression, SVM, XGBoost)
* Passenger survival analytics dashboard


---

## 📜 License

This project is intended for educational and learning purposes. Feel free to fork, modify, and improve it.
