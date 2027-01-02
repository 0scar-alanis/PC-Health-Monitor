import tkinter as tk

import psutil

get_total_phyiscal_memory = psutil.virtual_memory().total

get_memory_available = psutil.virtual_memory().available

get_memory_percentage = (get_total_phyiscal_memory - get_memory_available) / get_total_phyiscal_memory * 100

get_memory_free = psutil.virtual_memory().free

def create_memory_frame(parent):
    memory_frame = tk.Frame(parent, width=400, height=400, background="darkgrey")
    memory_frame.columnconfigure(0, weight=1)
    memory_frame.grid_propagate(0)
    memory_title_label(memory_frame)
    total_virtual_memory(memory_frame)
    display_total_virtual_memory(memory_frame)
    virtual_memory_available(memory_frame)
    display_virtual_memory_available(memory_frame)
    memory_percentage(memory_frame)
    display_memory_percentage(memory_frame)
    memory_free(memory_frame)
    display_memory_free(memory_frame)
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
    print_total_virutal_memory = tk.Label(frame, text=f'{get_total_phyiscal_memory}', font="Arial 12", background="white", relief="ridge")
    print_total_virutal_memory.grid(column=1, row=1,sticky="e")

def virtual_memory_available(frame):
    memory_available = tk.Label(frame, text="Memory Available:", font="Arial 12", background="white", relief="ridge")
    memory_available.grid(sticky="w")

def display_virtual_memory_available(frame):
    print_memory_available = tk.Label(frame, text=f'{get_memory_available}%', font="Arial 12", background="white", relief="ridge")
    print_memory_available.grid(column=1, row=2,sticky="e")

def memory_percentage(frame):
    memory_percent = tk.Label(frame, text="Memory Percentage:", font="Arial 12", background="white",relief="ridge")
    memory_percent.grid(sticky="w")

def display_memory_percentage(frame):
    print_memory_percentage = tk.Label(frame, text=f'{get_memory_percentage:.2f}%', font="Arial 12", background="white", relief="ridge")
    print_memory_percentage.grid(column=1, row=3,sticky="e")

def memory_free(frame):
    ram_usage_label = tk.Label(frame, text="Memory Free:", font="Arial 12", background="white", relief="ridge")
    ram_usage_label.grid(sticky="w")

def display_memory_free(frame):
    print_memory_free = tk.Label(frame, text=f'{get_memory_free}', font="Arial 12", background="white", relief="ridge")
    print_memory_free.grid(column=1, row=4,sticky="e")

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