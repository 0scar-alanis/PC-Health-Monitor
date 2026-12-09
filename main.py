import tkinter as tk

root = tk.Tk()

# local modules
from cpu_frame import create_cpu_frame

from network_frame import create_network_frame

from memory_frame import create_memory_frame

from disks_frame import create_disks_frame

# make the window non-resizable
root.resizable(False, False)

# set window title
root.title("PC Health Monitor")

# set window dimnesions
root.geometry("800x800")

#----------------------------------------------------------------------------------------------------------------------#
cpu_frame = create_cpu_frame(root)

cpu_frame.grid(row = 0, column = 0)
#----------------------------------------------------------------------------------------------------------------------#
memory_frame = create_memory_frame(root)

memory_frame.grid(row=1, column=0)

#----------------------------------------------------------------------------------------------------------------------#
network_frame = create_network_frame(root)

network_frame.grid(row=0, column=1)

#----------------------------------------------------------------------------------------------------------------------#
disks_frame = create_disks_frame(root)

disks_frame.grid(row=1, column=1)

#----------------------------------------------------------------------------------------------------------------------#


#program goes brrr
root.mainloop() 
