import tkinter as tk

def create_cpu_frame(parent):
    cpu_frame = tk.Frame(parent, width=400, height=400, background="lightgrey")
    cpu_frame.columnconfigure(0, weight = 1)
    cpu_frame.grid_propagate(0)
    cpu_title_label(cpu_frame)
    cpu_usage_label(cpu_frame)
    display_cpu_usage(cpu_frame)
    physical_cores_label(cpu_frame)
    display_physical_cores(cpu_frame)
    cpu_cores_label(cpu_frame)
    display_cpu_cores(cpu_frame)
    cpu_frequency_label(cpu_frame)
    display_cpu_frequency(cpu_frame)
    return cpu_frame

def cpu_title_label(frame):
    cpu_title_label = tk.Label(frame, text="CPU", font="Arial 15", background="white", relief="raised")
    cpu_title_label.grid()

def cpu_usage_label(frame):
    cpu_usage_label = tk.Label(frame, text="CPU Usage:", font="Arial 12", background="white", relief="ridge",)
    cpu_usage_label.grid(sticky="w")

def display_cpu_usage(frame):
    print_cpu_usage = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_cpu_usage.grid(column=1, row=1,sticky="e")
    
def physical_cores_label(frame):
    physical_cores_label = tk.Label(frame, text="Physical Cores:", font="Arial 12", background="white", relief="ridge")
    physical_cores_label.grid(sticky="w")

def display_physical_cores(frame):
    print_physical_cores = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_physical_cores.grid(column=1, row=2,sticky="e")

def display_physical_cores(frame):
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
