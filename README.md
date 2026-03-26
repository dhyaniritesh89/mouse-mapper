# Mouse Mapper Utility

A desktop utility to remap mouse buttons to custom keyboard shortcuts and macros.

## Features
- Dynamic mouse button detection
- Custom key mapping (e.g. Ctrl+C, Ctrl+V)
- Tkinter-based GUI
- Persistent configuration using JSON
- Debounce handling to prevent repeated triggers

## Tech Stack
- Python
- pynput (for input hooks)
- Tkinter (GUI)

## How to Run

```bash
python3 -m venv venv
source venv/bin/activate
pip install pynput
sudo apt install python3-tk
python main.py