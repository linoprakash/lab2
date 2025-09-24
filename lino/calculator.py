import tkinter as tk

def click(event):
    current = entry.get()
    text = event.widget.cget("text")

    if text == "=":
        try:
            result = str(eval(current))
            entry.delete(0, tk.END)
            entry.insert(0, result)
        except Exception as e:
            entry.delete(0, tk.END)
            entry.insert(0, "Error")
    elif text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, text)

root = tk.Tk()
root.title("Calculator")
root.geometry("600x800")


entry = tk.Entry(root, font="Arial 30", borderwidth=7, relief=tk.RIDGE, justify='right')
entry.pack(fill=tk.BOTH, ipadx=8, ipady=15, pady=10, padx=10)

button_frame = tk.Frame(root)
button_frame.pack()
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["C"]
]

for row in buttons:
    btn_row = tk.Frame(button_frame)
    btn_row.pack(expand=True, fill="both")
    for btn_text in row:
        btn = tk.Button(btn_row, text=btn_text, font="Arial 18", height=2, width=4)
        btn.pack(side="left", expand=True, fill="both")
        btn.bind("<Button-1>", click)


root.mainloop()
