import tkinter as tk


def add_task():
    """Placeholder function to handle adding tasks."""

    print("Testing! It works!")


root = tk.Tk()
root.title("Simple To-do list")
root.geometry("700x300+200+200")
# default size(x,y) and position(left, top)


# Creating 2 frames for organizing layout
input_frame = tk.Frame(root) 
task_frame = tk.Frame(root)

input_frame.pack()
task_frame.pack(padx = 10, fill = 'x')
# 10 px padded horizontally 

entry = tk.Entry(input_frame, width=35)
btn = tk.Button(input_frame, text = "Add task", command= add_task)

entry.focus()

# Specifying row and column in grid
entry.grid(row=0, column=0)
btn.grid(row=0, column=1, padx=5) # Add spacing between entry and button

root.mainloop()
# Start the GUI event loop
