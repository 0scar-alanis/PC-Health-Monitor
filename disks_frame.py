import tkinter as tk

def create_disks_frame(parent):
    disks_frame = tk.Frame(parent, width=400, height=400, background="red")
    disks_frame.columnconfigure(0, weight=1)
    disks_frame.grid_propagate(0)
    create_disks_label_title(disks_frame)
    create_device_label(disks_frame)
    create_device_label(disks_frame)
    return disks_frame

def create_disks_label_title(frame):
    disks_title_label = tk.Label(frame, text="Disks", font="Arial 12", background="pink", relief="solid")
    disks_title_label.grid()

def create_device_label(frame):
    device_label = tk.Label(frame, texts="Device:", font="Arial 12", background="pink", relief="solid")
    device_label.grid()

def create_mount_point_label(frame):
    mount_point_label = tk.Label(frame, text="Mount Point:", font="Arial 12", background="pink", relief="solid")
    mount_point_label.grid()

def create_filesystem_label(frame):
    filesystem_label = tk.Label(frame, text="Filesystem:", font="Arial 12", background="pink", relief="solid")
    filesystem_label.grid()

def create_total_filesytem_label(frame):
    total_filesystem_label = tk.Label(frame, text="")