import tkinter as tk
from tkinter import ttk
from function import erev_taki

def calculate_erev_taki():
    name1 = entry_name1.get().strip()
    name2 = entry_name2.get().strip()

    if not name1 or not name2:
        result_label.config(text="Erev Taki Result: please enter both names")
        return

    try:
        result = erev_taki(name1, name2)
        result_label.config(text=f"Erev Taki Result: {result}")
    except Exception as e:
        result_label.config(text="Erev Taki Result: error")

root = tk.Tk()
root.title("Erev Taki Calculator")
root.geometry("400x300")
root.resizable(False, False)

label_name1 = ttk.Label(root, text="Enter Name 1:")
label_name1.pack(pady=10)

entry_name1 = ttk.Entry(root)
entry_name1.pack(pady=5)

label_name2 = ttk.Label(root, text="Enter Name 2:")
label_name2.pack(pady=10)

entry_name2 = ttk.Entry(root)
entry_name2.pack(pady=5)

calculate_button = ttk.Button(root, text="Calculate Erev Taki", command=calculate_erev_taki)
calculate_button.pack(pady=20)

result_label = ttk.Label(root, text="Erev Taki Result:")
result_label.pack(pady=10)

root.bind("<Return>", lambda event: calculate_erev_taki())

entry_name1.focus()

root.mainloop()
