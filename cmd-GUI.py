import tkinter as tk
import os

#functions

def command_execution() -> None:
    """This function executes the command inserted by the endpoint user."""
    user_command = Command_entry.get()  #Collects the data in the entry field

    if user_command.strip().lower() == "cls":
        Output_box.config(state="normal")
        Output_box.delete("1.0", "end")  #Deletes the contents of the text box
        Output_box.config(state="disabled")
        return

    output = os.popen(user_command).read()  #Executes the command

    Output_box.config(state="normal")  # unlock output box


    if not output.strip():
        Output_box.insert("end", "Error: please provide a proper command\n") #Output errors

    else:
        Output_box.insert("end", output + "\n"*2)   #Outputs command's output

    Output_box.config(state="disabled")  # lock it again



#UI features:

# Main window
main =tk.Tk()
main.title("Command Line- GUI")
main.geometry("400x400")
main.iconbitmap("terminal_contrast-white.ico")
main.resizable(True,True)


# --- GRID CONFIGURATION ---
main.grid_rowconfigure(1, weight=1)      # output row expands vertically
main.grid_columnconfigure(1, weight=1)   # middle column expands horizontally


# UI widgets
Command_label = tk.Label(main, text="Command:")
Command_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

Command_entry = tk.Entry(main)
Command_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

Execute_button = tk.Button(main, text="Execute", command=command_execution)
Execute_button.grid(row=0, column=2, padx=10, pady=10)



# The output bubble (Only in read mode except when a user presses on the "Execute" button
Output_box = tk.Text(main, width=45, height=20)  #The output of the cmd command will be displayed here; the size of this thing
Output_box.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="nsew") #Where to place it
Output_box.config(state="disabled") #Now the user can't enter anything into this text box, since its read only!




main.mainloop()