import tkinter as tk

# local modules
from cpu_frame import create_cpu_frame, create_cpu_title_label

root = tk.Tk()

# make the window non-resizable
root.resizable(False, False)

# set window title
root.title("PC Health Monitor")

# set window dimnesions
root.geometry("800x800")


#----------------------------------------------------------------------------------------------------------------------#

cpu_frame = create_cpu_frame(root)

#set CPU frame position
cpu_frame.grid(row = 0, column = 0)

cpu_frame.columnconfigure(0, weight = 1)

#create 
cpu_title_label = create_cpu_title_label(cpu_frame)

# attach label to cpu frame
cpu_title_label.grid()

#all widgets propagate their dimensions. 
#when you want to make them fit to be a certain size,
#w.grid_propagate(0) where w is the widget whose size you want to forces
cpu_frame.grid_propagate(0)

#----------------------------------------------------------------------------------------------------------------------#
#set dimesions for Disk frame
memory_frame = tk.Frame(root, width = 400, height = 400,background = "yellow")

#set Disk frame position
memory_frame.grid(row = 1, column = 0)

memory_label = tk.Label(memory_frame, text = "Memory", font = "Arial 12", background = "pink", relief = "solid")

#set the column weight for the Memory frame to center the label
memory_frame.columnconfigure(0, weight = 1)

#slaps the label onto the Memory frame 
memory_label.grid()

#all widgets propagate their dimensions. 
#when you want to make them fit to be a certain size,
#w.grid_propagate(0) where w is the widget whose size you want to forces
memory_frame.grid_propagate(0)

#----------------------------------------------------------------------------------------------------------------------#
#set dimensions for RAM_frame
network_frame = tk.Frame(root, width = 400, height = 400, background = "green")

network_frame.grid(row = 0, column = 1)

network_label = tk.Label(network_frame, text = "Network", font = "Arial 12", background = "pink", relief = "solid")

#sets the column weight for the RAM frame to center the label
network_frame.columnconfigure(0, weight = 1)

network_label.grid()

network_frame.grid_propagate(0)

#----------------------------------------------------------------------------------------------------------------------#
#set dimensions for the GPU frame 

disks_frame = tk.Frame(root, width = 400, height = 400, background = "red")

disks_frame.grid(row = 1, column = 1)

disks_label  = tk.Label(disks_frame, text = "Disks", font = "Arial 12", background = "pink", relief = "solid")

disks_label.grid()

disks_frame.columnconfigure(0, weight = 1)

disks_frame.grid_propagate(0)


#----------------------------------------------------------------------------------------------------------------------#


#program goes brrr
root.mainloop() 
