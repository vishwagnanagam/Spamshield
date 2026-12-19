# ScamShield: AI-Powered Scam Detection and Prevention

Think Before You Click. Stay Safe with ScamShield.

## 1. Requirements
- Windows 11, Python 3.10+ (tick "Add Python to PATH" when installing)
- VS Code
- Free API keys: Google Gemini (https://aistudio.google.com/apikey) and Tavily (https://app.tavily.com)
- Tesseract OCR for screenshots (https://github.com/UB-Mannheim/tesseract/wiki), or use EasyOCR (see Troubleshooting)

## 2. Setup (VS Code terminal, PowerShell)
```powershell
cd path\to\ScamShield
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```
If activation is blocked: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then retry.

## 3. API keys
Open `.env` and paste your keys after `GEMINI_API_KEY=` and `TAVILY_API_KEY=`. Do not share this file.

## 4. Tesseract
Install Tesseract. If it is not found, add to `.env`:
`TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe`

## 5. Database
`scamshield.db` is created automatically on first launch. Delete the file to reset all data.

## 6. Run
```powershell
streamlit run app.py
```
The app opens at http://localhost:8501.

## Troubleshooting
- **"GEMINI_API_KEY is missing"**: `.env` must be in the same folder as `app.py`; restart Streamlit after editing.
- **Gemini API error 404**: change `GEMINI_MODEL` in `.env` to a current Gemini Flash model name.
- **Gemini error 429**: free-tier limit reached; wait a minute.
- **Tesseract not found**: install it and set `TESSERACT_CMD`, or run `pip install easyocr` and set `OCR_ENGINE=easyocr`.
- **`streamlit` not recognized**: activate the venv first, or use `python -m streamlit run app.py`.

## Privacy
Links are never opened. Submitted text is treated as untrusted, long digit strings (9+) are masked and content is truncated before saving to the local database. Passwords are hashed with salted PBKDF2-SHA256.
