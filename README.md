# G-Code Simulator

A Python-based simulator for interpreting and visualizing CNC G-code toolpaths.

## 🚀 Features
- Parses G0 (rapid) and G1 (linear) commands
- Simulates tool movement using coordinate transformations
- Visualizes toolpath using matplotlib
- Differentiates rapid and cutting motion
- Modular architecture (parser, simulator, visualizer)

## 🧠 How It Works
1. **Parser** → Reads G-code and extracts commands  
2. **Simulator** → Maintains machine state and computes movement  
3. **Visualizer** → Plots toolpath for validation  

## 📊 Output

![Toolpath](output.png)

## 🛠 Tech Stack
- Python
- Data Structures
- Matplotlib

## ▶️ Run Project
```bash
pip install -r requirements.txt
python main.py