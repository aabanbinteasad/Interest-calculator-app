import tkinter as tk

def calculate_interest():
    try:
        p = float(principal_entry.get())
        t = float(time_entry.get())
        r = float(rate_entry.get())

        si = (p * t * r) / 100

        ci = p * ((1 + r/100) ** t) - p

        result_si.set(f"Simple Interest: {si:.2f}")
        result_ci.set(f"Compound Interest: {ci:.2f}")

    except ValueError:
        result_si.set("Invalid input")
        result_ci.set("")
        
root = tk.Tk()
root.title("Interest Calculator")
root.geometry("350x350")

tk.Label(root, text="Enter Principal Amount:").pack(pady=5)
principal_entry = tk.Entry(root)
principal_entry.pack()

tk.Label(root, text="Enter Time (years):").pack(pady=5)
time_entry = tk.Entry(root)
time_entry.pack()

tk.Label(root, text="Enter Rate (%):").pack(pady=5)
rate_entry = tk.Entry(root)
rate_entry.pack()

tk.Button(root, text="Calculate Interest", command=calculate_interest).pack(pady=15)

result_si = tk.StringVar()
result_ci = tk.StringVar()

tk.Label(root, textvariable=result_si, font=("Arial", 12)).pack(pady=5)
tk.Label(root, textvariable=result_ci, font=("Arial", 12)).pack(pady=5)

root.mainloop()
