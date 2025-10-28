import subprocess
import sys
import os
import time
import webbrowser
from threading import Thread

def run_backend():
    """Start the FastAPI backend server"""
    os.chdir('backend')
    subprocess.run([sys.executable, 'run.py'])

def run_frontend():
    """Start the React frontend server"""
    os.chdir('frontend')
    subprocess.run(['npm', 'run', 'dev'])

def open_browser():
    """Open browser after servers start"""
    time.sleep(8)  # Wait for servers to start
    webbrowser.open('http://localhost:3000')
    webbrowser.open('http://localhost:8000/api/docs')

if __name__ == "__main__":
    print("🚀 Starting AIKshetratech Office Management System...")
    print("📁 Backend: http://localhost:8000")
    print("🌐 Frontend: http://localhost:3000")
    print("📚 API Docs: http://localhost:8000/api/docs")
    print("⏳ Starting servers...")
    
    # Start browser in separate thread
    Thread(target=open_browser, daemon=True).start()
    
    # Since we can't run two subprocesses easily in one terminal,
    # we'll run backend and instruct user to start frontend separately
    print("\n🔧 Starting Backend Server...")
    run_backend()