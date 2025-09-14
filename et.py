import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

# Global list to store expenses
expenses = []

# Function to add expense
def add_expense():
    try:
        amount = float(amount_entry.get())
        category = category_combobox.get()
        note = note_entry.get()

        if category == "":
            messagebox.showwarning("Warning", "Please select a category.")
            return

        expenses.append({"amount": amount, "category": category, "note": note})

        # Clear fields
        amount_entry.delete(0, tk.END)
        note_entry.delete(0, tk.END)
        category_combobox.set("")

        messagebox.showinfo("Success", "Expense added successfully!")

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid amount.")

# Function to show summary
def show_summary():
    if not expenses:
        messagebox.showinfo("Summary", "No expenses recorded yet.")
        return

    summary_window = tk.Toplevel(root)
    summary_window.title("Expense Summary")
    summary_window.geometry("400x300")

    categories = {}
    for exp in expenses:
        categories[exp["category"]] = categories.get(exp["category"], 0) + exp["amount"]

    total = sum(categories.values())

    # Display summary in UI
    row = 0
    for cat, amt in categories.items():
        tk.Label(summary_window, text=f"{cat}: ₹{amt:.2f}").grid(row=row, column=0, sticky="w", padx=10, pady=5)
        row += 1

    tk.Label(summary_window, text=f"Total: ₹{total:.2f}", font=("Arial", 12, "bold")).grid(row=row, column=0, sticky="w", padx=10, pady=10)

    # Show pie chart
    def show_chart():
        plt.pie(categories.values(), labels=categories.keys(), autopct="%1.1f%%")
        plt.title("Expense Distribution")
        plt.show()

    chart_btn = tk.Button(summary_window, text="Show Chart", command=show_chart)
    chart_btn.grid(row=row+1, column=0, pady=10)

# Main window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x300")

# UI Elements
tk.Label(root, text="Amount (₹):").pack(pady=5)
amount_entry = tk.Entry(root)
amount_entry.pack(pady=5)

tk.Label(root, text="Category:").pack(pady=5)
category_combobox = ttk.Combobox(root, values=["Food", "Transport", "Shopping", "Bills", "Entertainment", "Other"])
category_combobox.pack(pady=5)

tk.Label(root, text="Note (optional):").pack(pady=5)
note_entry = tk.Entry(root)
note_entry.pack(pady=5)

add_btn = tk.Button(root, text="Add Expense", command=add_expense)
add_btn.pack(pady=10)

summary_btn = tk.Button(root, text="Show Summary", command=show_summary)
summary_btn.pack(pady=10)

root.mainloop()
