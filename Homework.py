import tkinter as tk
from tkinter import messagebox

def calculate_simple_interest():
    try:
        principal = float(principal_entry.get())
        time = float(time_entry.get())
        rate = float(rate_entry.get())

        if principal < 0 or time < 0 or rate < 0:
            messagebox.showerror("Input Error", "Principal, Time, and Rate cannot be negative.")
            return

        simple_interest = (principal * time * rate) / 100
        result_label.config(text=f"Simple Interest: {simple_interest:.2f}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers for all fields.")
    except Exception as e:
        messagebox.showerror("An error occurred", str(e))

app = tk.Tk()
app.title("Interest calculator app")
app.geometry("400x400")

app.grid_rowconfigure(0, weight=1)
app.grid_rowconfigure(1, weight=1)
app.grid_rowconfigure(2, weight=1)
app.grid_rowconfigure(3, weight=1)
app.grid_rowconfigure(4, weight=1)
app.grid_rowconfigure(5, weight=1)
app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)

principal_label = tk.Label(app, text="Principal Amount:")
principal_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")
principal_entry = tk.Entry(app)
principal_entry.grid(row=0, column=1, padx=10, pady=5, sticky="w")

time_label = tk.Label(app, text="Time (in years):")
time_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
time_entry = tk.Entry(app)
time_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")

rate_label = tk.Label(app, text="Rate of Interest (%):")
rate_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
rate_entry = tk.Entry(app)
rate_entry.grid(row=2, column=1, padx=10, pady=5, sticky="w")

calculate_button = tk.Button(app, text="Calculate Simple Interest", command=calculate_simple_interest)
calculate_button.grid(row=3, column=0, columnspan=2, pady=20)

result_label = tk.Label(app, text="Simple Interest: ", font=("Arial", 12, "bold"))
result_label.grid(row=4, column=0, columnspan=2, pady=10)

app.mainloop()
