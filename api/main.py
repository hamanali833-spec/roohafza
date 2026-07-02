from fastapi import FastAPI
import joblib
import uvicorn
from pydantic import BaseModel
from utils import clean_text
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = FastAPI()

model = joblib.load(os.path.join(BASE_DIR, "models", "roohafza_model.pkl"))
Vectorizer = joblib.load(os.path.join(BASE_DIR, "models", "Vecrorizer.pkl"))


def get_db():
    conn = sqlite3.connect(
        os.path.join(BASE_DIR, "roohafza.db")

    )
    return conn
def create_table():
    conn = get_db()
    conn.execute('''
         CREATE TABLE IF NOT EXISTS history(
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 text TEXT,
                 emotion TEXT,
                 timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                 )
            ''' )
    conn.commit()
    conn.close()

create_table()

@app.get("/history")
def history():
    conn = get_db()
    cursor = conn.execute(
        "SELECT text, emotion, timestamp FROM history ORDER BY id DESC"
    )
    rows = cursor.fetchall()
    conn.close()

    result = []
    for row in rows:
        result.append({
            "text" : row[0],
            "emotion" : row[1],
            "timestamp" : row[2],   
        })
    return {"history" : result}




class TextInput(BaseModel):
    text : str  

@app.get("/")
def home():
    return {"message" : "Roohafza ApI Ready"}

@app.post("/predict")
def predict(input: TextInput):
    clean = clean_text(input.text)
    vector = Vectorizer.transform([clean])
    emotion = model.predict(vector)[0]

    conn = get_db()
    conn.execute(
        "INSERT INTO HISTORY (text, emotion) VALUES(?, ?)",
        (input.text, emotion)
    )
    conn.commit()
    conn.close()
    return {"emotion" :  emotion }

 








