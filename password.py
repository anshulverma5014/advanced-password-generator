import tkinter as tk
from tkinter import messagebox
import random
import string

# Function to generate password
def generate_password():
    length = int(length_entry.get())

    lower = string.ascii_lowercase if var_lower.get() else ""
    upper = string.ascii_uppercase if var_upper.get() else ""
    digits = string.digits if var_digits.get() else ""
    symbols = string.punctuation if var_symbols.get() else ""

    all_chars = lower + upper + digits + symbols

    if all_chars == "":
        messagebox.showerror("Error", "Select at least one option!")
        return

    password = "".join(random.choice(all_chars) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# Copy to clipboard
def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# GUI setup
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x350")
root.resizable(False, False)

# Title
tk.Label(root, text="🔐 Password Generator", font=("Arial", 16, "bold")).pack(pady=10)

# Length
tk.Label(root, text="Password Length:").pack()
length_entry = tk.Entry(root)
length_entry.insert(0, "12")
length_entry.pack()

# Options
var_lower = tk.IntVar(value=1)
var_upper = tk.IntVar(value=1)
var_digits = tk.IntVar(value=1)
var_symbols = tk.IntVar(value=1)

tk.Checkbutton(root, text="Include Lowercase", variable=var_lower).pack()
tk.Checkbutton(root, text="Include Uppercase", variable=var_upper).pack()
tk.Checkbutton(root, text="Include Numbers", variable=var_digits).pack()
tk.Checkbutton(root, text="Include Symbols", variable=var_symbols).pack()

# Generate Button
tk.Button(root, text="Generate Password", command=generate_password, bg="green", fg="white").pack(pady=10)

# Output
password_entry = tk.Entry(root, font=("Arial", 12), justify="center")
password_entry.pack(pady=5)

# Copy Button
tk.Button(root, text="Copy Password", command=copy_password, bg="blue", fg="white").pack(pady=5)

# Run
root.mainloop()