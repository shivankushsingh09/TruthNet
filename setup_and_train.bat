@echo off
echo ==========================================
echo TruthNet - Setup and Training
echo ==========================================
echo.
echo Installing requirements...
python -m pip install -r backend/requirements.txt
echo.
echo Training Model...
python backend/src/train.py
echo.
echo Setup Complete! You can now run 'run_backend.bat'
pause
