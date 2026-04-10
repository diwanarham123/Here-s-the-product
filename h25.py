import tkinter as tk
from tkinter import messagebox

def calculate_product():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        product = num1 * num2
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, f"The product is: {product}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers for both fields.")

root = tk.Tk()
root.title("Getting Started with Widgets")
root.geometry("400x300")

description_label = tk.Label(root, text="Enter two numbers below and click 'Calculate Product' to see their product.", wraplength=350)
description_label.pack(pady=10)

label_num1 = tk.Label(root, text="Enter first number:")
label_num1.pack(pady=5)
entry_num1 = tk.Entry(root)
entry_num1.pack(pady=5)

label_num2 = tk.Label(root, text="Enter second number:")
label_num2.pack(pady=5)
entry_num2 = tk.Entry(root)
entry_num2.pack(pady=5)

calculate_button = tk.Button(root, text="Calculate Product", command=calculate_product)
calculate_button.pack(pady=10)

result_text = tk.Text(root, height=2, width=30)
result_text.pack(pady=10)

root.mainloop()