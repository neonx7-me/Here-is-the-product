import tkinter as tk
from tkinter import messagebox


def calculate_product():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        product = num1 * num2
        result_label.config(text=f"Product: {product:.2f}", fg="green")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")


root = tk.Tk()
root.title("Multiplication")
root.geometry("350x220")
root.configure(bg="#f0f0f0")

tk.Label(root, text="Multiply Two Numbers", font=(
    "Helvetica", 14), bg="#f0f0f0").pack(pady=10)

tk.Label(root, text="Number 1:", bg="#f0f0f0").pack()
entry1 = tk.Entry(root)
entry1.pack(pady=5)

tk.Label(root, text="Number 2:", bg="#f0f0f0").pack()
entry2 = tk.Entry(root)
entry2.pack(pady=5)

tk.Button(root, text="Calculate", command=calculate_product,
          bg="#4CAF50", fg="white").pack(pady=10)
result_label = tk.Label(root, text="", font=("Helvetica", 12), bg="#f0f0f0")
result_label.pack()

root.mainloop()
