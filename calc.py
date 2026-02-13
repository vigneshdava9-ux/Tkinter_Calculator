import tkinter as tk

def click(x):
    entry.insert(tk.END, x)

def clear():
    entry.delete(0, tk.END)

def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
def backspace():
    current = entry.get()
    if current:
        entry.delete(len(current) - 1, tk.END)


root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.configure(bg="black")
root.resizable(False, False)

entry = tk.Entry(
    root,
    font=("Times New Roman", 20),
    bg="gray",
    fg="white",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, pady=10)

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

r = 1
c = 0

for b in buttons:
    cmd = calc if b == "=" else lambda x=b: click(x)

    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Arial", 12),
        bg="orange" if b in "+-/*" else "gray",
        fg="white",
        bd=0,
        width=7,
        height=3,
    ).grid(row=r, column=c, padx=2, pady=2)

    c += 1
    if c == 4:
        r += 1
        c = 0

tk.Button(
    root,
    text="⌫",
    font=("Arial", 12),
    command=backspace,
    bg="orange",
    fg="white",
    bd=0,
    width=15,
    height=3,
).grid(row=r, column=0, columnspan=2, pady=5)

tk.Button(
    root,
    text="C",
    font=("Arial", 12),
    command=clear,
    bg="orange",
    fg="white",
    bd=0,
    width=15,
    height=3,
).grid(row=r, column=2, columnspan=2, pady=5)
root.mainloop()
