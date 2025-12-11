import tkinter as tk
root = tk.Tk()
root.title("CALCULATOR")
root.geometry("500x500")
root.config(bg="#7a5af5")
root.resizable(True, True)
title_label = tk.Label(root, text="Calculator",
                       font=("Arial", 28, "bold"),
                       bg="#7a5af5", fg="white")
title_label.pack(pady=10)
display = tk.Entry(root, font=("Arial", 24), border=0, relief="ridge", bg="#1e1e24", fg="white", justify="right")
display.pack(pady= 20, padx=10,ipady= 15) # Fill="x"

# Function to handle button clicks
def click(value):
    current_text = display.get()
    display.delete(0, tk.END)
    display.insert(tk.END, current_text + value)

# Function to clear the display
def clear():
    display.delete(0, tk.END)

# Function to evaluate expression
def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(tk.END, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")

# Frame for buttons
frame = tk.Frame(root, bg="#000000", bd=0)
frame.pack(pady=10)

# Button style
button_style = {
    "font": ("Arial", 18, "bold"),
    "bd": 0,
    "width": 5,
    "relief": "ridge",
}
# Button layout
buttons = [
    ("C", "#e74c3c", clear),
    ("÷", "#f39c12", lambda: click("/")),
    ("×", "#f39c12", lambda: click("*")),
    ("−", "#f39c12", lambda: click("-")),
    ("7", "#2f2f38", lambda: click("7")),
    ("8", "#2f2f38", lambda: click("8")),
    ("9", "#2f2f38", lambda: click("9")),
    ("+", "#f39c12", lambda: click("+")),
    ("4", "#2f2f38", lambda: click("4")),
    ("5", "#2f2f38", lambda: click("5")),
    ("6", "#2f2f38", lambda: click("6")),
    ("%","#f39c12",lambda: click("%")),
    ("1", "#2f2f38", lambda: click("1")),
    ("2", "#2f2f38", lambda: click("2")),
    ("3", "#2f2f38", lambda: click("3")),
    ("=","#27ae60", calculate),
    ("0", "#2f2f38", lambda: click("0")),
    (",", "#2f2f38", lambda: click(",")),
    (".", "#2f2f38", lambda: click(".")),
]
# Create buttons dynamically
row = 0
col = 0
for (text, color, cmd) in buttons:
    if text == "=":
        btn = tk.Button(frame, text=text, bg=color, fg="white", command=cmd,height=5, **button_style)
        btn.grid(row=row, column=col, padx=8, pady=8, rowspan=2)
    else:
        btn = tk.Button(frame, text=text, bg=color, fg="white", command=cmd,height=2, **button_style)
        btn.grid(row=row, column=col, padx=8, pady=8)
    col += 1
    if col == 4:
        row += 1
        col = 0
root.mainloop()
