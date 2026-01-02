import tkinter as tk
'''import Tkinter modules
tk is an alias for easy access'''

# Button click handler
def press(v):
    entry.insert(tk.END, v)
    '''Called when a number or operator button is pressed
    Inserts the pressed value at the end of Entry widget'''

def clear():
    entry.delete(0, tk.END)
    '''Clears the calculator screen
    Deletes all characters from index 0 to end'''
    
def backspace():
    current = entry.get()
    if current:
        entry.delete(len(current)-1, tk.END)
        '''Deletes last charcter if entry is not empty'''
        

def calc():
    try:
        result = eval(entry.get())
        '''entry.get() retrieves the expression (e.g. 5+3)
        eval() evaluates the string as a Python expression'''
        
        entry.delete(0, tk.END)   # Clear screen
        entry.insert(0, result)   # Display result
        
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid Expression")
        '''Handles invalid expressions (e.g. 5++)
        Displays error message instead of crashing'''

# Main window creation
root = tk.Tk()  # Creates the main application window
root.title("Calculator")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# Entry widget (display screen)
entry = tk.Entry(
    root,
    font=("Times New Roman", 20),
    bg="#2d2d2d",
    fg="white",
    bd=0,
    justify="right"
)

'''Text input field
Acts as calculator display
Right aligned for better calculator look'''

entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)

# Button labels
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

# Dynamic button creation
r = 1
c = 0

for b in buttons:
    cmd = calc if b == "=" else lambda x=b: press(x)

    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Calibri", 14),
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/" else "#3a3a3a",
        fg="white",
        bd=0
    ).grid(row=r, column=c, padx=6, pady=6)

    c += 1
    if c == 4:
        r += 1
        c = 0

# Clear button
tk.Button(
    root,
    text="C",
    command=clear,
    font=("Calibri", 14),
    bg="#ff3b3b",
    fg="white",
    bd=0,
    width=22,
    height=2
).grid(row=r, column=0, columnspan=3, pady=8)

#Backspace Button
tk.Button(
    root,
    text="B",
    command=backspace,
    font=("Calibri", 14),
    bg="#555555",
    fg="white",
    bd=0,
    width=20,
    height=2
    
).grid(row=r, column=2, columnspan=3, pady=8)

root.mainloop()
'''Keeps the window running
Listens for user interactions'''
