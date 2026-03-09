import tkinter as tk

def show_greeting():
    user_name = name_entry.get()
    if user_name == "":
        result_label.config(text="Please enter a name")
    else:
        result_label.config(text="Hello " + user_name + ". Welcome to DS3850.")

def clear_fields():
    name_entry.delete(0, tk.END)
    result_label.config(text="")

root = tk.Tk()
root.title("Name Greeter")
root.geometry("300x200")

tk.Label(root, text="Enter your nam:").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Button(root, text="Greet Me", command=show_greeting).pack()
tk.Button(root, text="Clear", command=clear_fields).pack()
result_label = tk.Label(root, text="")
result_label.pack()
root.mainloop()