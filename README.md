# ControlX Engine 🚀
### Advanced Control Systems Analysis & Verification Dashboard

ControlX is a professional engineering tool that transforms dry system dynamics calculations into an interactive, visual, and high-performance product. It combines the symbolic power of `SymPy`, the numerical precision of `SciPy/Control`, and a premium `React` dashboard.

## ✨ Features
- **Real-time Simulation**: Adjust system parameters (Mass, Damping, Stiffness, Resistance, etc.) and see the response update instantly.
- **Unified Engine**: Single core for Mechanical (Spring-Mass-Damper) and Electrical (RLC) system analysis.
- **Metric Extraction**: Automated calculation of %Overshoot, Settling Time, Rise Time, and Steady-State value.
- **Premium UI**: Glassmorphism design with dark mode, interactive Recharts plots, and smooth transitions.
- **Symbolic Verification**: Automatic LaTeX generation for transfer functions.

## 🏗 Project Structure
- `backend/`: FastAPI server and `ControlEngine` logic.
- `frontend/`: React-based dashboard (Vite).
- `run_product.py`: Unified launcher script.
- `requirements.txt`: Updated Python dependencies.

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.12+
- Node.js (for frontend)

### 2. Setup
Ensure you are in the project root and have your virtual environment active.
```bash
./venv/bin/pip install -r requirements.txt
cd frontend && npm install && cd ..
```

### 3. Launch the Product
Run the unified script:
```bash
python run_product.py
```
- **Dashboard**: [http://localhost:5173](http://localhost:5173)
- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)

## 🛠 Tech Stack
- **Backend**: Python, FastAPI, SymPy, NumPy, SciPy, Control.
- **Frontend**: React, Vite, Recharts, Lucide Icons, Framer Motion.
- **Design**: Vanilla CSS with Glassmorphism.

---
*Developed for MECH3422 - Modeling and Control of Dynamic Systems Verification.*
