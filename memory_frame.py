import tkinter as tk

def create_memory_frame(parent):
    memory_frame = tk.Frame(parent, width=400, height=400, background="lightgrey")
    memory_frame.columnconfigure(0, weight=1)
    memory_frame.grid_propagate(0)
    memory_title_label(memory_frame)
    total_ram_label(memory_frame)
    used_ram_label(memory_frame)
    available_ram_label(memory_frame)
    ram_usage_label(memory_frame)
    total_swap_label(memory_frame)
    used_swap_label(memory_frame)
    return memory_frame

def memory_title_label(frame):
    memory_title_label = tk.Label(frame, text="Memory", font="Arial 14", background="white", relief="raised")
    memory_title_label.grid()

def total_ram_label(frame):
    total_ram_label = tk.Label(frame, text="Total RAM:", font="Arial 12", background="white", relief="ridge")
    total_ram_label.grid(sticky="w")

def used_ram_label(frame):
    used_ram_label = tk.Label(frame, text="Used RAM:", font="Arial 12", background="white", relief="ridge")
    used_ram_label.grid(sticky="w")

def available_ram_label(frame):
    available_ram_label = tk.Label(frame, text="Available Ram:", font="Arial 12", background="white",relief="ridge")
    available_ram_label.grid(sticky="w")

def ram_usage_label(frame):
    ram_usage_label = tk.Label(frame, text="RAM Usage:", font="Arial 12", background="white", relief="ridge")
    ram_usage_label.grid(sticky="w")

def total_swap_label(frame):
    total_swap_label = tk.Label(frame, text="Total Swap:", font="Arial 12", background="white", relief="ridge")
    total_swap_label.grid(sticky="w")

def used_swap_label(frame):
    used_swap_label = tk.Label(frame, text="Used Swap", font="Arial 12", background="white", relief="ridge")
    used_swap_label.grid(sticky="w")