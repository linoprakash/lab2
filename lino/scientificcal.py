import tkinter as tk
from math import *


root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("400x600")
root.resizable(False, False)


equation = tk.StringVar()
entry = tk.Entry(root, textvariable=equation, font=("Arial", 20), bd=10, insertwidth=2, width=14,
                 borderwidth=4, relief="ridge", justify='right')
entry.grid(row=0, column=0, columnspan=5, pady=20)


def press(key):
    equation.set(equation.get() + str(key))


def clear():
    equation.set("")


def equal():
    try:
        result = str(eval(equation.get()))
        equation.set(result)
    except Exception as e:
        equation.set("Error")


def apply_function(func):
    try:
        expr = equation.get()
        value = eval(expr)
        result = ""
        if func == 'sin':
            result = sin(radians(value))
        elif func == 'cos':
            result = cos(radians(value))
        elif func == 'tan':
            result = tan(radians(value))
        elif func == 'log':
            result = log10(value)
        elif func == 'ln':
            result = log(value)
        elif func == 'sqrt':
            result = sqrt(value)
        elif func == 'exp':
            result = exp(value)
        elif func == '1/x':
            result = 1 / value
        equation.set(str(result))
    except Exception:
        equation.set("Error")


buttons = [
    ('7', '8', '9', '/', 'C'),
    ('4', '5', '6', '*', '('),
    ('1', '2', '3', '-', ')'),
    ('0', '.', '=', '+', '^')
]

scientific_buttons = [
    ('sin', 'cos', 'tan', 'log'),
    ('ln', 'sqrt', 'exp', '1/x'),
    ('pi', 'e')
]


for i, row in enumerate(buttons):
    for j, button in enumerate(row):
        if button == '=':
            tk.Button(root, text=button, width=5, height=2, font=('Arial', 14),
                      command=equal).grid(row=i+1, column=j, padx=5, pady=5)
        elif button == 'C':
            tk.Button(root, text=button, width=5, height=2, font=('Arial', 14),
                      command=clear).grid(row=i+1, column=j, padx=5, pady=5)
        elif button == '^':
            tk.Button(root, text=button, width=5, height=2, font=('Arial', 14),
                      command=lambda: press("**")).grid(row=i+1, column=j, padx=5, pady=5)
        else:
            tk.Button(root, text=button, width=5, height=2, font=('Arial', 14),
                      command=lambda b=button: press(b)).grid(row=i+1, column=j, padx=5, pady=5)


for i, row in enumerate(scientific_buttons):
    for j, button in enumerate(row):
        if button in ['pi', 'e']:
            val = str(pi) if button == 'pi' else str(e)
            tk.Button(root, text=button, width=5, height=2, font=('Arial', 14),
                      command=lambda v=val: press(v)).grid(row=i+6, column=j, padx=5, pady=5)
        else:
            tk.Button(root, text=button, width=5, height=2, font=('Arial', 14),
                      command=lambda f=button: apply_function(f)).grid(row=i+6, column=j, padx=5, pady=5)

root.mainloop()
