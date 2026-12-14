"""Simple Python login form."""

import tkinter as tk
from tkinter import messagebox


def login():
    """Validate username and password."""
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "12345":
        messagebox.showinfo("Success", "Login successful!")
    else:
        messagebox.showerror("Error", "Invalid credentials!")


# Create application window
root = tk.Tk()
root.title("Login Form")
root.geometry("350x250")

# Username field
tk.Label(root, text="Username").pack(pady=5)
username_entry = tk.Entry(root)
username_entry.pack()

# Password field
tk.Label(root, text="Password").pack(pady=5)
password_entry = tk.Entry(root, show="*")
password_entry.pack()

# Login button
tk.Button(root, text="Login", command=login).pack(pady=20)

# Start application
root.mainloop()