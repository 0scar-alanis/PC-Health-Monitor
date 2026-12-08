import tkinter as tk

def create_cpu_frame(parent):
    cpu_frame = tk.Frame(parent, width=400, height=400, background="navy")
    cpu_frame.columnconfigure(0, weight = 1)
    cpu_frame.grid_propagate(0)
    create_cpu_title_label(cpu_frame)
    return cpu_frame

def create_cpu_title_label(frame):
    cpu_title_label = tk.Label(frame, text="CPU", font="Arial 12", background="pink", relief="solid")
    cpu_title_label.grid()
