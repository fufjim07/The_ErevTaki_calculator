import tkinter as tk

def calculate():
    x = int(entry.get())
    label.config(text=f"תוצאה: {x * 2}")

root = tk.Tk()
root.title("אפליקציה פשוטה")

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="חשב", command=calculate)
button.pack()

label = tk.Label(root, text="תוצאה:")
label.pack()

root.mainloop()
