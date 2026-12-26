import tkinter as tk

def create_memory_frame(parent):
    memory_frame = tk.Frame(parent, width=400, height=400, background="lightgrey")
    memory_frame.columnconfigure(0, weight=1)
    memory_frame.grid_propagate(0)
    memory_title_label(memory_frame)
    total_ram_label(memory_frame)
    display_total_ram(memory_frame)
    used_ram_label(memory_frame)
    display_used_ram(memory_frame)
    available_ram_label(memory_frame)
    display_ram_available(memory_frame)
    ram_usage_label(memory_frame)
    display_ram_usage(memory_frame)
    total_swap_label(memory_frame)
    display_total_swap(memory_frame)
    used_swap_label(memory_frame)
    display_used_swap(memory_frame)
    return memory_frame

def memory_title_label(frame):
    memory_title_label = tk.Label(frame, text="Memory", font="Arial 15", background="white", relief="raised")
    memory_title_label.grid()

def total_ram_label(frame):
    total_ram_label = tk.Label(frame, text="Total RAM:", font="Arial 12", background="white", relief="ridge")
    total_ram_label.grid(sticky="w")

def display_total_ram(frame):
    print_total_ram = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_total_ram.grid(column=1, row=1,sticky="e")

def used_ram_label(frame):
    used_ram_label = tk.Label(frame, text="Used RAM:", font="Arial 12", background="white", relief="ridge")
    used_ram_label.grid(sticky="w")

def display_used_ram(frame):
    print_used_ram = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_used_ram.grid(column=1, row=2,sticky="e")

def available_ram_label(frame):
    available_ram_label = tk.Label(frame, text="Available Ram:", font="Arial 12", background="white",relief="ridge")
    available_ram_label.grid(sticky="w")

def display_ram_available(frame):
    print_ram_available = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_ram_available.grid(column=1, row=3,sticky="e")

def ram_usage_label(frame):
    ram_usage_label = tk.Label(frame, text="RAM Usage:", font="Arial 12", background="white", relief="ridge")
    ram_usage_label.grid(sticky="w")

def display_ram_usage(frame):
    print_ram_usage = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_ram_usage.grid(column=1, row=4,sticky="e")

def total_swap_label(frame):
    total_swap_label = tk.Label(frame, text="Total Swap:", font="Arial 12", background="white", relief="ridge")
    total_swap_label.grid(sticky="w")

def display_total_swap(frame):
    print_total_swap = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_total_swap.grid(column=1, row=5,sticky="e")

def used_swap_label(frame):
    used_swap_label = tk.Label(frame, text="Used Swap", font="Arial 12", background="white", relief="ridge")
    used_swap_label.grid(sticky="w")

def display_used_swap(frame):
    print_used_swap = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_used_swap.grid(column=1, row=6,sticky="e")