import tkinter as tk

def create_disks_frame(parent):
    disks_frame = tk.Frame(parent, width=400, height=400, background="lightgrey")
    disks_frame.columnconfigure(0, weight=1)
    disks_frame.grid_propagate(0)
    disks_label_title(disks_frame)
    device_label(disks_frame)
    display_device(disks_frame)
    mountpoint_label(disks_frame)
    display_mountpoint(disks_frame)
    filesystem_label(disks_frame)
    display_filesystem(disks_frame)
    disk_total_label(disks_frame)
    display_disk_total(disks_frame)
    disk_used_label(disks_frame)
    display_disk_used(disks_frame)
    disk_free_label(disks_frame)
    display_disk_free(disks_frame)
    disk_usage_label(disks_frame)
    display_disk_usage(disks_frame)
    disk_bytes_read_label(disks_frame)
    display_bytes_read(disks_frame)
    disk_bytes_written_label(disks_frame)
    display_bytes_written(disks_frame)
    return disks_frame


def disks_label_title(frame):
    disks_title_label = tk.Label(frame, text="Disks", font="Arial 15", background="white", relief="raised")
    disks_title_label.grid()

def device_label(frame):
    device = tk.Label(frame, text="Device:", font="Arial 12", background="white", relief="ridge")
    device.grid(sticky="w")

def display_device(frame):
    print_device = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_device.grid(column=1, row=1,sticky="e")

def mountpoint_label(frame):
    mount_point_label = tk.Label(frame, text="Mount Point:", font="Arial 12", background="white", relief="ridge")
    mount_point_label.grid(sticky="w")

def display_mountpoint(frame):
    print_mountpoint = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_mountpoint.grid(column=1, row=2,sticky="e")

def filesystem_label(frame):
    filesystem_label = tk.Label(frame, text="Filesystem Type:", font="Arial 12", background="white", relief="ridge")
    filesystem_label.grid(sticky="w")

def display_filesystem(frame):
    print_filesystem = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_filesystem.grid(column=1, row=3,sticky="e")

def disk_total_label(frame):
    total_filesystem_label = tk.Label(frame, text="Total Filesystem Capacity:", font="Arial 12", background="white", relief="ridge")
    total_filesystem_label.grid(sticky="w")

def display_disk_total(frame):
    print_disk_total = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_disk_total.grid(column=1, row=4,sticky="e")

def disk_used_label(frame):
    occupied_storage_space = tk.Label(frame, text="Occupied Storage Space:", font="Arial 12", background="white", relief="ridge")
    occupied_storage_space.grid(sticky="w")

def display_disk_used(frame):
    print_disk_used = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_disk_used.grid(column=1, row=5,sticky="e")

def disk_free_label(frame):
    disk_free = tk.Label(frame, text="Free Disk:", font="Arial 12", background="white", relief="ridge")
    disk_free.grid(sticky="w")

def display_disk_free(frame):
    print_disk_free = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_disk_free.grid(column=1, row=6,sticky="e")

def disk_usage_label(frame):
    disk_usage = tk.Label(frame, text="Disk Usage:", font="Arial 12", background="white", relief="ridge")
    disk_usage.grid(sticky="w")

def display_disk_usage(frame):
    print_disk_usage = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_disk_usage.grid(column=1, row=7,sticky="e")

def disk_bytes_read_label(frame):
    disk_bites_read = tk.Label(frame, text="Disk Bytes Read:", font="Arial 12", background="white", relief="ridge")
    disk_bites_read.grid(sticky="w")

def display_bytes_read(frame):
    print_disk_bytes_read = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_disk_bytes_read.grid(column=1, row=8, sticky="e")

def disk_bytes_written_label(frame):
    disk_bytes_written = tk.Label(frame, text="Disk Bytes Written:", font="Arial", background="white", relief="ridge")
    disk_bytes_written.grid(sticky="w")

def display_bytes_written(frame):
    print_disk_bytes_written = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_disk_bytes_written.grid(column=1, row=9, sticky="e")