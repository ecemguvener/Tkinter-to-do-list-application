import tkinter as tk


task = []
def toggle_task(task_info):
    task_label = task_info['label'] # Specifying the key

    # Checking if a task is done
    if task_info['done']:
        task_label.config(fg='white', font=('TkDefaultFont', 10, 'normal'))
        # (for ground, font)
        task_info['done'] = False

    else:
        task_label.config(fg='grey', font=('TkDefaultFont', 10, 'overstrike'))
        # (for ground, font)
        task_info['done'] = True



def add_task():
    """Placeholder function to handle adding tasks."""
    task_text = entry.get().strip()
    if task_text == '':
        return
    else:
        task_label = tk.Label(task_frame, text=task_text, anchor="w")
        # west, aligned to left 
        task_label.pack(fill='x', pady=2)
        #  x akes available of horixontal space
        task_info = {'label': task_label, 'done': False}

        # Binding task into function 
        task_label.bind("<Button-1>", lambda event: toggle_task(task_info))
        # (binding it to, the function that we want to call)


        entry.delete(0, tk.END)

root = tk.Tk()
root.title("Simple To-do list")
root.geometry("700x300+200+200")
# Default size(x,y) and position(left, top)


# Creating 2 frames for organizing layout
input_frame = tk.Frame(root) 
task_frame = tk.Frame(root)

input_frame.pack()
task_frame.pack(padx = 10, fill = 'x') # 10 px padded horizontally 

entry = tk.Entry(input_frame, width=35)
entry.bind("<Return>", lambda event: add_task())
btn = tk.Button(input_frame, text = "Add task", command= add_task)

entry.focus()

# Specifying row and column in grid
entry.grid(row=0, column=0)
btn.grid(row=0, column=1, padx=5) # Add spacing between entry and button

root.mainloop()
# Start the GUI event loop
