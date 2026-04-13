import subprocess
import time
import os
import sys

def run():
    # 1. Start Backend
    print("🚀 Starting FastAPI Backend...")
    backend_proc = subprocess.Popen(
        ["./venv/bin/python", "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"],
        cwd=os.getcwd()
    )
    
    # 2. Wait a bit for backend to initialize
    time.sleep(2)
    
    # 3. Start Frontend
    print("🎨 Starting React Frontend...")
    frontend_proc = subprocess.Popen(
        ["npm", "run", "dev"],
        cwd=os.path.join(os.getcwd(), "frontend")
    )
    
    print("\n" + "="*50)
    print("CONTROLX ENGINE IS RUNNING")
    print("Backend: http://localhost:8000")
    print("Frontend: http://localhost:5173")
    print("="*50 + "\n")
    
    try:
        while True:
            time.sleep(1)
            if backend_proc.poll() is not None:
                print("Backend stopped. Exiting...")
                break
            if frontend_proc.poll() is not None:
                print("Frontend stopped. Exiting...")
                break
    except KeyboardInterrupt:
        print("\nStopping services...")
        backend_proc.terminate()
        frontend_proc.terminate()

if __name__ == "__main__":
    run()
