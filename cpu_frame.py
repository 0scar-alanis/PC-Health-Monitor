import tkinter as tk

def create_cpu_frame(parent):
    cpu_frame = tk.Frame(parent, width=400, height=400, background="lightgrey")
    cpu_frame.columnconfigure(0, weight = 1)
    cpu_frame.grid_propagate(0)
    cpu_title_label(cpu_frame)
    cpu_usage_label(cpu_frame)
    physical_cores_label(cpu_frame)
    cpu_cores_label(cpu_frame)
    cpu_frequency_label(cpu_frame)
    return cpu_frame

def cpu_title_label(frame):
    cpu_title_label = tk.Label(frame, text="CPU", font="Arial 12", background="white", relief="solid")
    cpu_title_label.grid()

def cpu_usage_label(frame):
    cpu_usage_label = tk.Label(frame, text="CPU Usage:", font="Arial 12", background="white", relief="solid",)
    cpu_usage_label.grid(sticky="w")

def physical_cores_label(frame):
    physical_cores_label = tk.Label(frame, text="Physical Cores", font="Arial 12", background="white", relief="solid")
    physical_cores_label.grid(sticky="w")

def cpu_cores_label(frame):
    cpu_cores_label = tk.Label(frame, text="Logical CPUs:", font="Arial 12", background="white", relief="solid")
    cpu_cores_label.grid(sticky="w")

def cpu_frequency_label(frame):
    cpu_frequency_label = tk.Label(frame, text="CPU Frequency:", font="Arial 12", background="white", relief="solid")
    cpu_frequency_label.grid(sticky="w")