# 🎵 **SongGauge – AI-Powered Song Popularity Predictor**

SongGauge is an AI-driven web application that predicts the popularity of a song based on musical, lyrical, and structural attributes. Built using **Flask**, **Tailwind CSS**, **Machine Learning**, and **MongoDB**, it provides real-time predictions, data storage, and rich analytics visualizations including genre trends, tempo distribution, lyrical depth insights, and popularity progression by year.

---

## 🚀 Features

### 🔍 **Song Popularity Prediction**

* Predicts popularity using a trained ML model
* Inputs include:

  * Song length
  * Number of instruments
  * Release year
  * Genre
  * Tempo category
  * Lyrical content level

### 📊 **Interactive Analytics Dashboard**

* Genre-wise popularity analysis
* Year-wise trend line graphs
* Tempo & lyrical distribution charts
* Filterable results
* Export analytics data as CSV

### 💾 **Database Integration**

* Stores each prediction in MongoDB
* Data is used for real-time analytics

### 🎨 **Modern UI**

* TailwindCSS + custom theme
* Fully responsive design
* Clean forms & elegant charts

---

## 🛠️ Tech Stack

| Layer      | Technology             |
| ---------- | ---------------------- |
| Backend    | Flask (Python)         |
| Frontend   | HTML, Tailwind CSS, JS |
| ML         | Scikit-Learn, Joblib   |
| Charts     | Chart.js               |
| Database   | MongoDB Atlas          |
| Deployment | PythonAnywhere         |

---

## 📂 Project Structure

```
SongGauge/
│── app.py
│── model/
│    ├── best_model.pkl
│    └── scaler.pkl
│── templates/
│    ├── home.html
│    ├── index.html
│    └── analytics.html
│── static/
│    └── logo.png
│── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```sh
git clone https://github.com/yourusername/SongGauge.git
cd SongGauge
```

### 2️⃣ Install Dependencies

```sh
pip install -r requirements.txt
```

### 3️⃣ Set MongoDB Connection

Inside **app.py**:

```python
MONGO_URL = "your_mongodb_connection_string"
```

### 4️⃣ Run the App

```sh
python app.py
```

---

##  Model Training 

If you want to retrain the model:

```python
from joblib import dump
dump(best_model, "model/best_model.pkl")
dump(scaler, "model/scaler.pkl")
```

---

## 🌐 Deployment

### Deploy on **PythonAnywhere**

* Upload project files
* Create virtual environment
* Configure WSGI file
* Add MongoDB network access

---


## 🤝 Contributing

Contributions are welcome!
Feel free to open an issue or submit a PR.

---

## 📄 License

This project is licensed under the **MIT License**.

---

## ⭐ Support the Project

If you like **SongGauge**, please star the repo ⭐
Your support motivates continued improvements!

---


