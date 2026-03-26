import json
import time
import threading
import tkinter as tk
from tkinter import ttk

from pynput import mouse
from pynput.keyboard import Key, Controller

keyboard = Controller()

CONFIG_FILE = "config.json"

def get_key(key_str):
    try:
        return getattr(Key, key_str)
    except AttributeError:
        return key_str


def execute_keys(keys):
    parsed = [get_key(k) for k in keys]

    for k in parsed:
        keyboard.press(k)

    for k in reversed(parsed):
        keyboard.release(k)



def load_config():
    try:
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    except:
        return {}


def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)



detected_buttons = set()
mapping = load_config()

last_trigger_time = {}
DEBOUNCE_TIME = 0.2


def on_click(x, y, button, pressed):
    if not pressed:
        return

    btn = str(button).split('.')[-1]

    if btn not in detected_buttons:
        detected_buttons.add(btn)
        app.add_button(btn)

    now = time.time()
    if btn in last_trigger_time and now - last_trigger_time[btn] < DEBOUNCE_TIME:
        return

    last_trigger_time[btn] = now

    if btn in mapping:
        execute_keys(mapping[btn])



class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Mouse Mapper")
        self.root.geometry("400x300")

        self.frame = ttk.Frame(root)
        self.frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.info_label = ttk.Label(
            self.frame,
            text="Click mouse buttons to detect them"
        )
        self.info_label.pack(pady=5)

        self.buttons_frame = ttk.Frame(self.frame)
        self.buttons_frame.pack(fill="both", expand=True)

        self.entries = {}

    def add_button(self, btn):
        row = ttk.Frame(self.buttons_frame)
        row.pack(fill="x", pady=2)

        label = ttk.Label(row, text=btn, width=15)
        label.pack(side="left")

        entry = ttk.Entry(row)
        entry.pack(side="left", fill="x", expand=True)

        if btn in mapping:
            entry.insert(0, "+".join(mapping[btn]))

        save_btn = ttk.Button(
            row,
            text="Save",
            command=lambda b=btn, e=entry: self.save_mapping(b, e)
        )
        save_btn.pack(side="right")

        self.entries[btn] = entry

    def save_mapping(self, btn, entry):
        value = entry.get().strip().lower()

        if not value:
            return

        keys = value.split("+")
        mapping[btn] = keys
        save_config(mapping)



root = tk.Tk()
app = App(root)

listener = mouse.Listener(on_click=on_click)
listener.start()

root.mainloop()