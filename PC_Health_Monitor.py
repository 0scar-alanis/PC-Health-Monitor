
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
CPU_label = tk.Label(CPU_frame, text = "CPU Information", font = "Arial 12", background = "pink", relief = "solid")

#slaps the CPU label onto the CPU frame
CPU_label.grid()

#----------------------------------------------------------------------------------------------------------------------#






#all widgets propagate their dimensions. 
#when you want to make them fit to be a certain size,
#w.grid_propagate(0) where w is the widget whose size you want to forces
CPU_frame.grid_propagate(0)


#set dimesions for Disk frame
Disk_frame = tk.Frame(root, width = 400, height = 400,background = "yellow")

#set Disk frame position
Disk_frame.grid(row = 0, column = 1)

#set dimensions for RAM_frame
RAM_frame = tk.Frame(root, width = 400, height = 400, background = "green")

RAM_frame.grid(row = 1, column = 0)

#set dimensions for the GPU frame 

GPU_frame = tk.Frame(root, width = 400, height = 400, background = "red")

GPU_frame.grid(row = 1, column = 1)


#program goes brrr
root.mainloop() 
