import tkinter as tk

import psutil

total_phyiscal_memory = psutil.virtual_memory().total

memory_available = psutil.virtual_memory().available

memory_percentage = (total_phyiscal_memory - memory_available) / total_phyiscal_memory * 100

def create_memory_frame(parent):
    memory_frame = tk.Frame(parent, width=400, height=400, background="darkgrey")
    memory_frame.columnconfigure(0, weight=1)
    memory_frame.grid_propagate(0)
    memory_title_label(memory_frame)
    total_virtual_memory(memory_frame)
    display_total_virtual_memory(memory_frame)
    virtual_memory_available(memory_frame)
    display_memory_available(memory_frame)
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
    memory_title_label = tk.Label(frame, text="Memory:", font="Arial 15", background="white", relief="raised")
    memory_title_label.grid()

def total_virtual_memory(frame):
    virtual_memory = tk.Label(frame, text="Total Virtual Memory:", font="Arial 12", background="white", relief="ridge")
    virtual_memory.grid(sticky="w")

def display_total_virtual_memory(frame):
    print_total_virutal_memory = tk.Label(frame, text=f'{total_phyiscal_memory}', font="Arial 12", background="white", relief="ridge")
    print_total_virutal_memory.grid(column=1, row=1,sticky="e")

def virtual_memory_available(frame):
    memory_available = tk.Label(frame, text="Memory Available:", font="Arial 12", background="white", relief="ridge")
    memory_available.grid(sticky="w")

def display_memory_available(frame):
    print_memory_available = tk.Label(frame, text=f'{memory_available, memory_percentage}', font="Arial 12", background="white", relief="ridge")
    print_memory_available.grid(column=1, row=2,sticky="e")


# continue here:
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