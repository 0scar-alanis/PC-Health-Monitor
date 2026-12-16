import tkinter as tk

def create_disks_frame(parent):
    disks_frame = tk.Frame(parent, width=400, height=400, background="red")
    disks_frame.columnconfigure(0, weight=1)
    disks_frame.grid_propagate(0)
    disks_label_title(disks_frame)
    device_label(disks_frame)
    mountpoint_label(disks_frame)
    filesystem_label(disks_frame)
    disk_total_label(disks_frame)
    disk_used_label(disks_frame)
    disk_free_label(disks_frame)
    disk_usage_label(disks_frame)
    disk_bytes_read_label(disks_frame)
    disk_bytes_written_label(disks_frame)
    disk_bytes_read_label(disks_frame)
    return disks_frame

#done
def disks_label_title(frame):
    disks_title_label = tk.Label(frame, text="Disks", font="Arial 12", background="pink", relief="solid")
    disks_title_label.grid()
#done
def device_label(frame):
    device_label = tk.Label(frame, text="Device:", font="Arial 12", background="pink", relief="solid")
    device_label.grid()
#done
def mountpoint_label(frame):
    mount_point_label = tk.Label(frame, text="Mount Point:", font="Arial 12", background="pink", relief="solid")
    mount_point_label.grid()
#done
def filesystem_label(frame):
    filesystem_label = tk.Label(frame, text="Filesystem Type:", font="Arial 12", background="pink", relief="solid")
    filesystem_label.grid()
#done
def disk_total_label(frame):
    total_filesystem_label = tk.Label(frame, text="Total Filesystem Capacity:", font="Arial 12", background="pink", relief="solid")
    total_filesystem_label.grid()
#done
def disk_used_label(frame):
    occupied_storage_space = tk.Label(frame, text="Occupied Storage Space:", font="Arial 12", background="pink", relief="solid")
    occupied_storage_space.grid()
#done
def disk_free_label(frame):
    disk_free = tk.Label(frame, text="Free Disk:", font="Arial 12", background="pink", relief="solid")
    disk_free.grid()
#done
def disk_usage_label(frame):
    disk_usage = tk.Label(frame, text="Disk Usage:", font="Arial 12", background="pink", relief="solid")
    disk_usage.grid()
#done
def disk_bytes_read_label(frame):
    disk_bites_read = tk.Label(frame, text="Disk Bytes Read:", font="Arial 12", background="pink", relief="solid")
    disk_bites_read.grid()
#done
def disk_bytes_written_label(frame):
    disk_bytes_written = tk.Label(frame, text="Disk Bytes Written:", font="Arial", background="pink", relief="solid")
    disk_bytes_written.grid()

def disk_bytes_read_speed_label(frame):
    disk_bytes_read_speed = tk.Label(frame, text="Disk Read Speed:", font="Arial 12", background="pink", relief="solid")
    disk_bytes_read_speed.grid()