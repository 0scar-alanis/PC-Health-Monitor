import tkinter as tk

def create_memory_frame(parent):
    memory_frame = tk.Frame(parent, width=400, height=400, background="yellow")
    memory_frame.columnconfigure(0, weight=1)
    memory_frame.grid_propagate(0)
    create_memory_title_label(memory_frame)
    create_total_ram_label(memory_frame)
    create_used_ram_label(memory_frame)
    create_available_ram_label(memory_frame)
    create_total_swap_label(memory_frame)
    create_used_swap_label(memory_frame)
    return memory_frame

def create_memory_title_label(frame):
    memory_title_label = tk.Label(frame, text="Memory", font="Arial 12", background="pink", relief="solid")
    memory_title_label.grid()

def create_total_ram_label(frame):
    total_ram_label = tk.Label(frame, text="Total RAM:", font="Arial 12", background="pink", relief="solid")
    total_ram_label.grid()

def create_used_ram_label(frame):
    used_ram_label = tk.Label(frame, text="Used RAM:", font="Arial 12", background="pink", relief="solid")
    used_ram_label.grid()

def create_available_ram_label(frame):
    available_ram_label = tk.Label(frame, text="Available Ram:", font="Arial 12", background="pink",relief="solid")
    available_ram_label.grid()

def create_ram_usage_label(frame):
    ram_usage_label = tk.Label(frame, text="RAM Usage:", font="Arial 12", background="pink", relief="solid")
    ram_usage_label.grid()

def create_total_swap_label(frame):
    total_swap_label = tk.Label(frame, text="Total Swap:", font="Arial 12", background="pink", relief="solid")
    total_swap_label.grid()

def create_used_swap_label(frame):
    used_swap_label = tk.Label(frame, text="Used Swap", font="Arial 12", background="pink", relief="solid")
    used_swap_label.grid()