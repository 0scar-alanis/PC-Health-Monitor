import tkinter as tk

def create_cpu_frame(parent):
    cpu_frame = tk.Frame(parent, width=400, height=400, background="navy")
    return cpu_frame

def create_cpu_title_label(frame):
    cpu_title_label = tk.Label(frame, text="CPU", font="Arial 12", background="pink", relief="solid")
    return cpu_title_label