import tkinter as tk

def create_network_frame(parent):
    network_frame = tk.Frame(parent, height=400, width=400, background="lightgrey")
    network_frame.columnconfigure(0, weight=1)
    network_frame.grid_propagate(0)
    network_title_label(network_frame)
    network_interface_label(network_frame)
    display_network_interface(network_frame)
    IPv4Address_label(network_frame)
    display_IPv4Address(network_frame)
    mac_address_label(network_frame)
    display_mac_address(network_frame)
    subnet_mask_label(network_frame)
    display_subnet_mask(network_frame)
    interface_status_label(network_frame)
    display_interface_status(network_frame)
    link_speed_label(network_frame)
    display_link_speed(network_frame)
    return network_frame

def network_title_label(frame):
    network_title = tk.Label(frame, text="Network", font="Arial 15", background="white", relief="raised")
    network_title.grid()

def network_interface_label(frame):
    network_interface = tk.Label(frame, text="Network Interface:", font="Arial 12", background="white", relief="ridge")
    network_interface.grid(sticky="w")

def display_network_interface(frame):
    print_network_interface = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_network_interface.grid(column=1, row=1,sticky="e")   

def IPv4Address_label(frame):
    IPv4_address = tk.Label(frame, text="IPv4Address:", font="Arial 12", background="white", relief="ridge")
    IPv4_address.grid(sticky="w")

def display_IPv4Address(frame):
    print_IPv4Address = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_IPv4Address.grid(column=1, row=2,sticky="e")   

def mac_address_label(frame):
    mac_address = tk.Label(frame, text="MAC Address:", font="Arial 12", background="white", relief="ridge")
    mac_address.grid(sticky="w")

def display_mac_address(frame):
    print_mac_address = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_mac_address.grid(column=1, row=3,sticky="e")   

def subnet_mask_label(frame):
    subnet_mask = tk.Label(frame, text="Subnet Mask:", font="Arial 12", background="white", relief="ridge")
    subnet_mask.grid(sticky="w")

def display_subnet_mask(frame):
    print_subnet_mask = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_subnet_mask.grid(column=1, row=4,sticky="e")   

def interface_status_label(frame):
    interface_status = tk.Label(frame, text="Interface Label:", font="Arial 12", background="white", relief="ridge")
    interface_status.grid(sticky="w")

def display_interface_status(frame):
    print_interface_status = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_interface_status.grid(column=1, row=5,sticky="e")   

def link_speed_label(frame):
    link_speed_label = tk.Label(frame, text="Link Speed:", font="Arial 12", background="white", relief="ridge")
    link_speed_label.grid(sticky="w")

def display_link_speed(frame):
    print_link_speed = tk.Label(frame, text="Result", font="Arial 12", background="white", relief="ridge")
    print_link_speed.grid(column=1, row=6,sticky="e")   