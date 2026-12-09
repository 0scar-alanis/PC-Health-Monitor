import tkinter as tk

def create_memory_frame(parent):
    memory_frame = tk.Frame(parent, width=400, height=400, background="yellow")
    memory_frame.columnconfigure(0, weight=1)
    memory_frame.grid_propagate(0)
    create_memory_title_label(memory_frame)
    return memory_frame

def create_memory_title_label(frame):
    memory_title_label = tk.Label(frame, text="Memory", font="Arial 12", background="pink", relief="solid")
    memory_title_label.grid()