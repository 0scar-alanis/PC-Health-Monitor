import tkinter as tk

def create_network_frame(parent):
    network_frame = tk.Frame(parent, height=400, width=400, background="Green")
    network_frame.columnconfigure(0, weight=1)
    network_frame.grid_propagate(0)
    create_network_title_label(network_frame)
    return network_frame

def create_network_title_label(frame):
    network_title_label = tk.Label(frame, text="Network", font="Arial 12", background="Pink", relief="solid")
    network_title_label.grid()

