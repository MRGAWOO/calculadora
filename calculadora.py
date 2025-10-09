import tkinter as tk

def update_entry(value):
    if value == '=':
        calculator()
    else:
        entry_var.set(entry_var.get() + str(value))

def calculator():
    try:
        result = eval(entry_var.get())
        entry_var.set(str(result))
    except:
        entry_var.set("Error")

def clear():
    entry_var.set("")

# main window
root = tk.Tk()
root.title("Calculator")
root.geometry("400x600")
root.resizable(False, False)

# entry widget
entry_var = tk.StringVar()
entry = tk.Entry(root, textvariable=entry_var, font=("Arial", 24), bd=10, insertwidth=2, width=14, borderwidth=4)
entry.grid(row=0, column=0, columnspan=4)

# button layout
button_texts = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

for i, text in enumerate(button_texts):
    if text == '=':
        button = tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 18),
                           command=calculator)
    else:
        button = tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 18),
                           command=lambda t=text: update_entry(t))
    button.grid(row=(i // 4) + 1, column=i % 4)

# clear button
clear_button = tk.Button(root, text="C", padx=20, pady=20, font=("Arial", 18), command=clear)
clear_button.grid(row=5, column=0, columnspan=4)

root.mainloop()
