from flask import Flask, render_template, request, jsonify
import numpy as np
import pandas as pd
import joblib
import statistics
from pymongo import MongoClient


# -------------------------------------------------------
# LOAD MODEL + SCALER
# -------------------------------------------------------

MODEL_PATH = "model/best_model.pkl"
SCALER_PATH = "model/scaler.pkl"

model = joblib.load(MODEL_PATH)
print(type(model))
scaler = joblib.load(SCALER_PATH)
print(type(scaler))

# -------------------------------------------------------
# MONGODB CONFIG
# -------------------------------------------------------

MONGO_URI = "mongodb+srv://baghelpriyanshu2003_db_user:SVrX7fegQQzcVTmG@songdata.srbxqbx.mongodb.net/?appName=SongData"
client = MongoClient(MONGO_URI)
db = client["SongData"]
collection = db["predictions"]


# -------------------------------------------------------
# CATEGORIES FROM NOTEBOOK
# -------------------------------------------------------

GENRES = ["Classical", "Jazz", "Pop", "Country", "Rap", "Rock"]
TEMPO_CAT = ["Slow", "Moderate", "Fast"]
LYRICS_CAT = ["Low", "Medium", "High"]


# -------------------------------------------------------
# FUNCTIONS FROM NOTEBOOK
# -------------------------------------------------------

def categorize_tempo(value):
    value = float(value)
    if value < 76:
        return "Slow"
    elif 76 <= value < 120:
        return "Moderate"
    else:
        return "Fast"

def build_lyrical_category(value):
    value = float(value)
    # qcut cannot be used in Flask, so approximate rules based on your dataset
    if value < 0.33:
        return "Low"
    elif value < 0.66:
        return "Medium"
    else:
        return "High"


# -------------------------------------------------------
# BUILD INPUT VECTOR (15 FEATURES)
# -------------------------------------------------------

def build_feature_vector(form):
    # PRINT EVERYTHING COMING FROM BROWSER
    print("=== FORM RECEIVED ===")
    print(form)
    print("=====================")

    # Safe extraction with .get()
    song_length = float(form.get("SongLength", 0))
    num_inst = float(form.get("NumInstruments", 0))
    year = int(form.get("ReleasedYear", 2000))

    genre = form.get("Genre")
    tempo_cat = form.get("TempoCategory")
    lyric_cat = form.get("LyricalContentCategory")

    # DEBUG: Check missing fields
    print("Genre:", genre)
    print("TempoCategory:", tempo_cat)
    print("LyricalContentCategory:", lyric_cat)

    if tempo_cat is None:
        raise Exception("❌ ERROR: TempoCategory NOT received from frontend!")
    if lyric_cat is None:
        raise Exception("❌ ERROR: LyricalContentCategory NOT received from frontend!")
    if genre is None:
        raise Exception("❌ ERROR: Genre NOT received from frontend!")

    vec = []

    # numeric
    vec.append(song_length)
    vec.append(num_inst)
    vec.append(year)

    # one-hot encoding
    for g in GENRES:
        vec.append(1 if genre == g else 0)

    for t in TEMPO_CAT:
        vec.append(1 if tempo_cat == t else 0)

    for l in LYRICS_CAT:
        vec.append(1 if lyric_cat == l else 0)

    return np.array([vec])





# -------------------------------------------------------
# FLASK APP
# -------------------------------------------------------

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/predict_page")
def predict_page():
    return render_template("index.html",
                           genres=GENRES,
                           tempos=TEMPO_CAT,
                           lyrics=LYRICS_CAT)




@app.route("/predict", methods=["POST"])
def predict():

    vector = build_feature_vector(request.form)

    # scale all 15 features
    vector_scaled = scaler.transform(vector)

    pred = float(model.predict(vector_scaled)[0])

    # save to DB
    collection.insert_one({
        "input": request.form.to_dict(),
        "vector": vector.tolist(),
        "prediction": pred
    })

    return render_template("index.html",
                           result=round(pred, 3))



@app.route("/analytics")
def analytics():
    return render_template("analytics.html")


@app.route("/api/data")
@app.route("/api/data")
def api_data():
    docs = list(collection.find())

    if not docs:
        return jsonify({"message": "no_data"})

    # Convert ObjectId → string
    for d in docs:
        d["_id"] = str(d["_id"])
        # Convert prediction to float (Mongo saves decimals differently)
        d["prediction"] = float(d["prediction"])

    # -------------------------
    # Aggregations
    # -------------------------

    genre_map = {g: [] for g in GENRES}
    tempo_map = {t: 0 for t in TEMPO_CAT}
    lyric_map = {l: 0 for l in LYRICS_CAT}
    year_map = {}

    for d in docs:
        inp = d["input"]
        pred = float(d["prediction"])

        genre = inp.get("Genre")
        tempo = inp.get("TempoCategory")
        lyric = inp.get("LyricalContentCategory")
        year = int(inp.get("ReleasedYear"))

        # Genre popularity
        if genre in genre_map:
            genre_map[genre].append(pred)

        # Tempo count
        if tempo in tempo_map:
            tempo_map[tempo] += 1

        # Lyrical count
        if lyric in lyric_map:
            lyric_map[lyric] += 1

        # Year popularity
        year_map.setdefault(year, []).append(pred)

    # Compute averages
    avg_genre = {
        g: (statistics.mean(vals) if vals else 0)
        for g, vals in genre_map.items()
    }

    avg_year = [
        {"year": y, "avg": statistics.mean(vals)}
        for y, vals in sorted(year_map.items())
    ]

    # Return everything needed by charts, table, filters
    return jsonify({
        "total_count": len(docs),
        "avg_genre": avg_genre,
        "tempo": tempo_map,
        "lyric": lyric_map,
        "avg_year": avg_year,
        "all_docs": docs            # ⭐ REQUIRED FOR TABLE + FILTERS
    })



if __name__ == "__main__":
    app.run(debug=True)
