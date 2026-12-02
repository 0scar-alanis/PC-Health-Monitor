
#import the module 
import tkinter as tk

root = tk.Tk()

#make the window non-resizable
root.resizable(False, False)

#set window title
root.title("PC Health Monitor")

#set window dimnesions
root.geometry("800x800")


#----------------------------------------------------------------------------------------------------------------------#
#The following code creates a frame for the CPU information and sets its dimensions, position, and label.

#set dimensions for CPU frame
CPU_frame = tk.Frame(root, width = 400, height = 400, background = "navy")

#set CPU frame position
CPU_frame.grid(row = 0, column = 0)

#set CPU label
CPU_label = tk.Label(CPU_frame, text = "CPU", font = "Arial 12", background = "pink", relief = "solid")

#set the column weight for the CPU frame to center the label
CPU_frame.columnconfigure(0, weight = 1)

#center the CPU label in the CPU frame

#slaps the CPU label onto the CPU frame
CPU_label.grid()

#all widgets propagate their dimensions. 
#when you want to make them fit to be a certain size,
#w.grid_propagate(0) where w is the widget whose size you want to forces
CPU_frame.grid_propagate(0)

#----------------------------------------------------------------------------------------------------------------------#
#set dimesions for Disk frame
Memory_frame = tk.Frame(root, width = 400, height = 400,background = "yellow")

#set Disk frame position
Memory_frame.grid(row = 1, column = 0)


Memory_label = tk.Label(Memory_frame, text = "Memory", font = "Arial 12", background = "pink", relief = "solid")

#set the column weight for the Memory frame to center the label
Memory_frame.columnconfigure(0, weight = 1)

#slaps the label onto the Memory frame 
Memory_label.grid()

#all widgets propagate their dimensions. 
#when you want to make them fit to be a certain size,
#w.grid_propagate(0) where w is the widget whose size you want to forces
Memory_frame.grid_propagate(0)

#----------------------------------------------------------------------------------------------------------------------#
#set dimensions for RAM_frame
RAM_frame = tk.Frame(root, width = 400, height = 400, background = "green")

RAM_frame.grid(row = 0, column = 1)

RAM_label = tk.Label(RAM_frame, text = "RAM", font = "Ariel 12", background = "pink", relief = "solid")

#sets the column weight for the RAM frame to center the label
RAM_frame.columnconfigure(0, weight = 1)

RAM_label.grid()

RAM_frame.grid_propagate(0)

#----------------------------------------------------------------------------------------------------------------------#
#set dimensions for the GPU frame 

GPU_frame = tk.Frame(root, width = 400, height = 400, background = "red")

GPU_frame.grid(row = 1, column = 1)

GPU_label  = tk.Label(GPU_frame, text = "GPU", font = "Ariel 12", background = "pink", relief = "solid")

GPU_label.grid()

GPU_frame.columnconfigure(0, weight = 1)

GPU_frame.grid_propagate(0)


#----------------------------------------------------------------------------------------------------------------------#


#program goes brrr
root.mainloop() 
