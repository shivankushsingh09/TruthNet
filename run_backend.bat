@echo off
echo Starting TruthNet Backend...
echo.
echo Please wait for the server to start at http://127.0.0.1:8000
echo Once the server is running, open 'frontend/index.html' in your browser.
echo.
cd backend
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
pause
