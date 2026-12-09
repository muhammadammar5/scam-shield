import os
import json
import sqlite3
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = FastAPI(title="ScamShield API")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# --- DATABASE SETUP (SQLite) ---
def init_db():
    conn = sqlite3.connect("scams.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            snippet TEXT,
            risk_score INTEGER,
            verdict TEXT,
            tactics TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# --- PYDANTIC SCHEMAS (Data Validation) ---
class ScanRequest(BaseModel):
    message: str

class ScamAnalysis(BaseModel):
    risk_score: int
    verdict: str
    tactics: list[str]
    advice: str

# --- ROUTES ---
@app.get("/")
def serve_frontend():
    return FileResponse("index.html")

@app.post("/analyze", response_model=ScamAnalysis)
def analyze_message(req: ScanRequest):
    if len(req.message.strip()) < 10:
        raise HTTPException(status_code=400, detail="Message too short to analyze.")

    prompt = f"""
    You are a cybersecurity forensic analyst. Analyze the following message for scam, phishing, or fake job indicators.
    Message: "{req.message}"
    Return a risk_score (0 to 100), a short verdict (e.g., 'High Risk Phishing', 'Likely Safe'),
    a list of psychological tactics used (e.g., 'Artificial Urgency', 'Too Good To Be True'),
    and one sentence of clear advice.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ScamAnalysis,
            ),
        )
        result = json.loads(response.text)

        conn = sqlite3.connect("scams.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO scans (snippet, risk_score, verdict, tactics) VALUES (?, ?, ?, ?)",
            (req.message[:60] + "...", result["risk_score"], result["verdict"], ", ".join(result["tactics"]))
        )
        conn.commit()
        conn.close()

        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
def get_history():
    conn = sqlite3.connect("scams.db")
    cursor = conn.cursor()
    cursor.execute("SELECT snippet, risk_score, verdict, tactics FROM scans ORDER BY id DESC LIMIT 5")
    rows = cursor.fetchall()
    conn.close()
    return [
        {"snippet": r[0], "risk_score": r[1], "verdict": r[2], "tactics": r[3]}
        for r in rows
    ]