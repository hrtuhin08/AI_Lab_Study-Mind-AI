@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto install
where py >nul 2>nul
if errorlevel 1 (
    python -m venv .venv
) else (
    py -3 -m venv .venv
)
if errorlevel 1 goto failed
:install
if exist ".venv\ready-v1" goto launch
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
echo installed > ".venv\ready-v1"
:launch
echo Open http://127.0.0.1:8501 if your browser does not open automatically.
".venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless false
if errorlevel 1 goto failed
exit /b 0
:failed
echo Check Python 3.12 and the internet connection. See README.md.
pause
exit /b 1
