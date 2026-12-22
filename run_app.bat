@echo off
REM Double-click to start the E-ledger explainer in your browser (http://localhost:8501)
cd /d "%~dp0"
python -m streamlit run app.py
pause
