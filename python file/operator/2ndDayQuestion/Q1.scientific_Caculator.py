
import tkinter as tk
import math

# Main Window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("420x570")
root.configure(bg="#172033")
root.resizable(False, False)

# Display
display = tk.Entry(
    root,
    font=("Arial", 25),
    bg="#E8EEF7",
    fg="#111827",
    justify="right",
    bd=10
)
display.pack(fill="x", padx=12, pady=20)

# Functions
def press(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)

def backspace():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    try:
        expression = display.get()

        functions = {
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "sqrt": math.sqrt,
            "log": math.log10,
            "ln": math.log,
            "pi": math.pi,
            "e": math.e,
            "abs": abs,
            "factorial": math.factorial
        }

        result = eval(
            expression.replace("^", "**"),
            {"__builtins__": {}},
            functions
        )

        clear()
        display.insert(0, str(result))

    except Exception:
        clear()
        display.insert(0, "Error")

# Button Layout
buttons = [
    ["7", "8", "9", "/", "C"],
    ["4", "5", "6", "*", "⌫"],
    ["1", "2", "3", "-", "("],
    ["0", ".", "=", "+", ")"],
    ["sin(", "cos(", "tan(", "sqrt(", "^"],
    ["log(", "ln(", "pi", "e", "factorial("]
]

frame = tk.Frame(root, bg="#172033")
frame.pack(expand=True, fill="both", padx=8)

for row in buttons:
    row_frame = tk.Frame(frame, bg="#172033")
    row_frame.pack(expand=True, fill="both")

    for item in row:
        if item == "C":
            command = clear
            color = "#DC2626"
        elif item == "⌫":
            command = backspace
            color = "#D97706"
        elif item == "=":
            command = calculate
            color = "#16A34A"
        else:
            command = lambda x=item: press(x)
            color = "#334155"

        tk.Button(
            row_frame,
            text=item,
            font=("Arial", 12, "bold"),
            bg=color,
            fg="white",
            activebackground="#64748B",
            relief="flat",
            command=command
        ).pack(
            side="left",
            expand=True,
            fill="both",
            padx=3,
            pady=4
        )

root.mainloop()
