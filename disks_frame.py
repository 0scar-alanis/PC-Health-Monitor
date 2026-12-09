import tkinter as tk

def create_disks_frame(parent):
    disks_frame = tk.Frame(parent, width=400, height=400, background="red")
    disks_frame.columnconfigure(0, weight=1)
    disks_frame.grid_propagate(0)
    create_disks_label_title(disks_frame)
    return disks_frame

def create_disks_label_title(frame):
    disks_title_label = tk.Label(frame, text="Disks", font="Arial 12", background="pink", relief="solid")
    
    disks_title_label.grid()