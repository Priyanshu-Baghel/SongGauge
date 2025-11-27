# 🎵 **SongGauge – AI-Powered Song Popularity Predictor**

**Contributor:** *Priyanshu Baghel*  
**Mentor:** *Dr. Abhishek Narwaria, Assistant Professor*  
**Under the Guidance of:** *Dr. Kusum Bharati*  

SongGauge is an AI-based system that predicts the popularity score of a song using its musical features such as tempo, lyrical content, number of instruments, genre, and more.  
The project includes:

- Machine Learning model development  
- Jupyter Notebook analysis  
- Web-based UI using Flask  
- Interactive analytics dashboard  
- MongoDB storage and insights  

This repository contains the complete code, notebook, and resources required to run and evaluate the project.

---

## 📌 Project Description

SongGauge uses machine learning to estimate a song's popularity score based on 15 curated features.  
The web application allows users to:

✔ Enter song attributes through an interactive UI  
✔ Predict popularity instantly  
✔ Store predictions in MongoDB  
✔ Visualize aggregated analytics  
✔ Export analytical data  

This system is built for academic, research, and demo purposes.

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

## Acknowledgement

This project was completed under the guidance of **Dr. Kusum Bharati.**
I sincerely thank her for her valuable support, constructive feedback, and continuous encouragement throughout the development of this project.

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


