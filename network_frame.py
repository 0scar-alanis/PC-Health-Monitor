import tkinter as tk

def create_network_frame(parent):
    network_frame = tk.Frame(parent, height=400, width=400, background="lightgrey")
    network_frame.columnconfigure(0, weight=1)
    network_frame.grid_propagate(0)
    network_title_label(network_frame)
    network_interface_label(network_frame)
    IPv4Address_label(network_frame)
    mac_address_label(network_frame)
    subnet_mask_label(network_frame)
    interface_status_label(network_frame)
    link_speed_label(network_frame)
    return network_frame

def network_title_label(frame):
    network_title = tk.Label(frame, text="Network:", font="Arial 12", background="white", relief="solid")
    network_title.grid()

def network_interface_label(frame):
    network_interface = tk.Label(frame, text="Network Interface:", font="Arial 12", background="white", relief="solid")
    network_interface.grid(sticky="w")

def IPv4Address_label(frame):
    IPv4_address = tk.Label(frame, text="IPv4Address:", font="Arial 12", background="white", relief="solid")
    IPv4_address.grid(sticky="w")

def mac_address_label(frame):
    mac_address = tk.Label(frame, text="MAC Address:", font="Arial 12", background="white", relief="solid")
    mac_address.grid(sticky="w")

def subnet_mask_label(frame):
    subnet_mask = tk.Label(frame, text="Subnet Mask:", font="Arial 12", background="white", relief="solid")
    subnet_mask.grid(sticky="w")

def interface_status_label(frame):
    interface_status = tk.Label(frame, text="Interface Label:", font="Arial 12", background="white", relief="solid")
    interface_status.grid(sticky="w")

def link_speed_label(frame):
    link_speed_label = tk.Label(frame, text="Link Speed:", font="Arial 12", background="white", relief="solid")
    link_speed_label.grid(sticky="w")

