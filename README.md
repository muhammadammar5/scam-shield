# ScamShield AI

**Forensic Scam, Phishing, and Fraudulent Job Offer Analysis Engine**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-Structured_Outputs-4285F4?style=flat-square&logo=google&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=flat-square&logo=tailwind-css&logoColor=white)

ScamShield AI is a full-stack forensic analysis web application built with **FastAPI**, **Google Gemini**, and **SQLite**. It evaluates suspicious emails, direct messages, and remote job listings in real time, returning a deterministic risk score (`0–100`), extracted social-engineering tactics, and actionable remediation guidance.

**Live Deployment:** https://scam-shield-production-b30e9b58.up.railway.app

---

## Problem Statement

Phishing campaigns, advance-fee fraud, and counterfeit remote job offers rely on subtle psychological manipulation that standard keyword filters frequently miss. ScamShield AI provides an automated forensic layer that decomposes unstructured text into structured threat indicators and logs historical scan telemetry for review.

---

## System Architecture

1. **Client Layer (`index.html`):** Captures user input and dispatches asynchronous `POST /analyze` JSON payloads via the browser Fetch API.
2. **Validation Layer (`Pydantic`):** Enforces strict schema validation on incoming requests (`ScanRequest`) and guarantees deterministic JSON structures on model outputs (`ScamAnalysis`).
3. **Inference Layer (`google-genai`):** Queries the Google Gemini API using `response_mime_type="application/json"` bound to the Pydantic response schema to prevent malformed or unstructured responses.
4. **Persistence Layer (`SQLite`):** Commits summarized scan metadata (`snippet`, `risk_score`, `verdict`, `tactics`) to `scams.db` and serves recent records via `GET /history`.

---

## Core Capabilities

- **Quantitative Risk Assessment:** Assigns a `0–100` threat score paired with a concise classification verdict.
- **Social-Engineering Tactic Extraction:** Identifies specific manipulation vectors (e.g., *Artificial Urgency*, *Advance-Fee Request*, *Authority Impersonation*).
- **Schema-Enforced LLM Inference:** Uses structured JSON generation to eliminate free-text parsing errors between the LLM and the frontend.
- **Automated Audit Trail:** Persists scan history in a relational SQLite database with asynchronous UI updates.
- **Interactive OpenAPI Specification:** Exposes auto-generated Swagger documentation at `/docs`.

---

## Technology Stack

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **LLM Inference** | Google Gemini API (`google-genai`) | Forensic classification and structured JSON generation |
| **Backend Framework** | Python, FastAPI, Uvicorn | Asynchronous REST API routing and ASGI server |
| **Data Validation** | Pydantic | Request payload validation and LLM output schema enforcement |
| **Database** | SQLite (`sqlite3`) | Lightweight relational storage for scan logs |
| **Frontend** | HTML5, Tailwind CSS, Vanilla JS | Responsive dark-mode UI and asynchronous API integration |
| **Hosting** | Render | Cloud deployment with automated GitHub CI/CD |

---

## Repository Structure

```text
scam-shield/
├── main.py            # FastAPI application, SQLite initialization, and Gemini inference logic
├── index.html         # Single-page frontend interface and Fetch API client
├── requirements.txt   # Python package dependencies
├── .gitignore         # Excludes .env credentials, virtual environments, and local .db files
└── README.md          # Project documentation
```

---

## Local Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/muhammadammar5/scam-shield.git](https://github.com/muhammadammar5/scam-shield.git)
cd scam-shield
```

### 2. Create a Virtual Environment and Install Dependencies
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# macOS / Linux:
source venv/bin/activate

python -m pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory and add your API key from [Google AI Studio](https://aistudio.google.com):
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 4. Start the Server
```bash
python -m uvicorn main:app --reload
```
- **Application UI:** `http://127.0.0.1:8000`
- **API Documentation (Swagger):** `http://127.0.0.1:8000/docs`

---

## API Endpoints

| Method | Endpoint | Request Body | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | None | Serves the frontend application (`index.html`) |
| `POST` | `/analyze` | `{"message": "string"}` | Evaluates text and returns `risk_score`, `verdict`, `tactics`, and `advice` |
| `GET` | `/history` | None | Returns the 5 most recent scan records from SQLite |
| `GET` | `/docs` | None | Interactive OpenAPI / Swagger testing interface |

---

## Deployment (Render)

1. Connect the `scam-shield` GitHub repository to a new **Web Service** on [Render](https://render.com).
2. Set the build and start commands:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
3. Add `GEMINI_API_KEY` under **Environment Variables** and deploy.

---

## License

MIT License