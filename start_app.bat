@echo off
echo Starting AIKshetratech Office Management System...
echo.

echo Starting MongoDB...
start cmd /k "mongod --dbpath C:\data\db"
timeout /t 5

echo Starting Backend Server...
cd backend
call venv\Scripts\activate
python run.py &

echo Starting Frontend Server...
cd ..\frontend
start cmd /k "npm run dev"

echo.
echo Both servers are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/api/docs
echo.
echo Press any key to stop all servers...
pause >nul

echo Stopping all servers...
taskkill /f /im node.exe 2>nul
taskkill /f /im python.exe 2>nul
taskkill /f /im mongod.exe 2>nul