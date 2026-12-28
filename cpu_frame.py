import tkinter as tk

import psutil as psu

cpu_percent = psu.cpu_percent(interval=1, percpu=False)

cpu_count = psu.cpu_count(logical=False)

def create_cpu_frame(parent):
    cpu_frame = tk.Frame(parent, width=400, height=400, background="darkgrey")
    cpu_frame.columnconfigure(0, weight = 1)
    cpu_frame.grid_propagate(0)
    cpu_title_label(cpu_frame)
    cpu_percent_label(cpu_frame)
    display_cpu_percent(cpu_frame)
    cpu_count_label(cpu_frame)
    display_cpu_count(cpu_frame)
    cpu_cores_label(cpu_frame)
    display_cpu_cores(cpu_frame)
    cpu_frequency_label(cpu_frame)
    display_cpu_frequency(cpu_frame)
    return cpu_frame

def cpu_title_label(frame):
    cpu_title_label = tk.Label(frame, text="CPU", font="Arial 15", background="white", relief="raised")
    cpu_title_label.grid()

def cpu_percent_label(frame):
    cpu_percent_label = tk.Label(frame, text="CPU Percent:", font="Arial 12", background="white", relief="ridge",)
    cpu_percent_label.grid(sticky="w")
    
def display_cpu_percent(frame):
    print_cpu_percent = tk.Label(frame, text=(f'{cpu_percent}%'), font="Arial 12", background="white", relief="ridge")
    print_cpu_percent.grid(column=1, row=1,sticky="e")
    
def cpu_count_label(frame):
    cpu_count_label = tk.Label(frame, text="CPU Count:", font="Arial 12", background="white", relief="ridge")
    cpu_count_label.grid(sticky="w")

def display_cpu_count(frame):
    print_cpu_count = tk.Label(frame, text=(f'{cpu_count}'), font="Arial 12", background="white", relief="ridge")
    print_cpu_count.grid(column=1, row=2,sticky="e")

def display_cpu_count(frame):
    print_physical_cores = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_physical_cores.grid(column=1, row=2, sticky="e")

def cpu_cores_label(frame):
    cpu_cores_label = tk.Label(frame, text="Logical CPUs:", font="Arial 12", background="white", relief="ridge")
    cpu_cores_label.grid(sticky="w")

def display_cpu_cores(frame):
    print_cpu_cores = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_cpu_cores.grid(column=1, row=3, sticky="e")

def cpu_frequency_label(frame):
    cpu_frequency_label = tk.Label(frame, text="CPU Frequency:", font="Arial 12", background="white", relief="ridge")
    cpu_frequency_label.grid(sticky="w")

def display_cpu_frequency(frame):
    print_cpu_frequency = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_cpu_frequency.grid(column=1, row=4, sticky="e")
