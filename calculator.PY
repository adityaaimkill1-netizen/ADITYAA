import tkinter as tk

# -------------------- MAIN WINDOW --------------------
root = tk.Tk()
root.title("ADITYA CACULATOR")
root.geometry("370x610")
root.config(bg="#121212")
root.resizable(False, False)

# -------------------- ENTRY DISPLAY --------------------
entry = tk.Entry(root, font=("Poppins", 30, "bold"),
                 bg="#1f1f1f", fg="#00FF99",
                 border=0, justify="right", insertbackground="#00FF99")
entry.pack(fill="x", ipady=20, padx=10, pady=25)

# -------------------- FUNCTIONS --------------------
def button_click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + value)

def button_clear():
    entry.delete(0, tk.END)

def button_equal():
    try:
        result = str(eval(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# -------------------- HOVER EFFECTS --------------------
def on_enter(e):
    e.widget["bg"] = "#00FF99"
    e.widget["fg"] = "black"

def on_leave(e):
    btn_text = e.widget["text"]
    if btn_text in {"+", "-", "*", "/"}:
        e.widget["bg"] = "#0077FF"
        e.widget["fg"] = "white"
    elif btn_text == "=":
        e.widget["bg"] = "#00FF99"
        e.widget["fg"] = "black"
    elif btn_text == "CLEAR":
        e.widget["bg"] = "#FF0033"
        e.widget["fg"] = "white"
    else:
        e.widget["bg"] = "#2f2f2f"
        e.widget["fg"] = "white"

# -------------------- BUTTON FRAME --------------------
frame = tk.Frame(root, bg="#121212")
frame.pack(pady=10)

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3)
]

# -------------------- CREATE BUTTONS --------------------
for (text, row, col) in buttons:
    if text == "=":
        bg_color = "#00FF99"
        fg_color = "black"
        cmd = button_equal
    elif text in {"+", "-", "*", "/"}:
        bg_color = "#0077FF"
        fg_color = "white"
        cmd = lambda t=text: button_click(t)
    else:
        bg_color = "#2f2f2f"
        fg_color = "white"
        cmd = lambda t=text: button_click(t)
    
    b = tk.Button(frame, text=text, font=("Poppins", 18, "bold"),
                  bg=bg_color, fg=fg_color, width=5, height=2,
                  relief="flat", activebackground="#00FF99",
                  activeforeground="black", command=cmd)
    b.grid(row=row, column=col, padx=6, pady=6)
    
    # Hover effects
    b.bind("<Enter>", on_enter)
    b.bind("<Leave>", on_leave)

# -------------------- CLEAR BUTTON --------------------
clear_btn = tk.Button(root, text="CLEAR", font=("Poppins", 18, "bold"),
                      bg="#FF0033", fg="white", width=25, height=6,
                      relief="flat", command=button_clear)
clear_btn.pack(pady=15)

clear_btn.bind("<Enter>", on_enter)
clear_btn.bind("<Leave>", on_leave)

# -------------------- RUN APP --------------------
root.mainloop()