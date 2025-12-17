# Internet Speed Widget

A lightweight cross-platform (Windows/Linux/macOS) floating internet speed widget.

## Features
- 10s sliding window graph
- Always-on-top draggable widget
- Resizable
- Low RAM usage (~45MB)
- Clean UI (no interaction on graph)

## Requirements
- Python 3.10+
- psutil
- PySide6
- pyqtgraph

## Install & Run
```bash
git clone https://github.com/yourusername/internet-speed-widget.git
cd internet-speed-widget
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
python main.py
