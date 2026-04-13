import subprocess
import os
import sys
import shutil

def build():
    print("🚀 Build işlemi başlatılıyor...")
    
    # 1. Frontend Build
    print("📦 Frontend derleniyor (npm run build)...")
    subprocess.run(["npm", "run", "build"], cwd="frontend", shell=True)
    
    # 2. PyInstaller ile Paketleme
    # --add-data "frontend/dist:frontend/dist" -> Frontend dosyalarını içeri gömer
    # --onefile -> Tek bir uygulama dosyası oluşturur
    # --name "ControlX" -> Uygulama adı
    
    # OS tespiti ve data ayırıcı (Windows için ; Linux/Mac için :)
    separator = ";" if os.name == "nt" else ":"
    
    print(f"🔨 Standart uygulama dosyası oluşturuluyor ({sys.platform})...")
    
    command = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--name", "ControlX",
        "--add-data", f"frontend/dist{separator}frontend/dist",
        "--add-data", f"backend{separator}backend",
        "--collect-all", "control",
        "--collect-all", "sympy",
        "backend/main.py"
    ]
    
    subprocess.run(command)
    
    print("\n" + "="*50)
    print("SUCCESS: Uygulama derlendi!")
    print(f"Dosya burada: {os.path.abspath('dist/ControlX')}")
    print("="*50)

if __name__ == "__main__":
    build()
