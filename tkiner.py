# tkiner.py
import tkinter as tk
from tkinter import ttk, font
# Make sure 'function.py' and 'tkiM.py' are in the same folder
from function import erev_taki
from tkiM import show_explanation

# --- Global Variables ---
# Easter egg: Konami code sequence
konami_sequence = ['Up', 'Up', 'Down', 'Down', 'Left', 'Right', 'Left', 'Right', 'b', 'a']
konami_index = 0

# --- Functions ---

def check_konami_code(event):
    """
    Tracks keystrokes to detect the Konami Code.
    """
    global konami_index
    key_map = {
        'Up': 'Up', 'Down': 'Down', 'Left': 'Left', 'Right': 'Right',
        'b': 'b', 'a': 'a'
    }
    
    if event.keysym in key_map and key_map[event.keysym] == konami_sequence[konami_index]:
        konami_index += 1
        if konami_index == len(konami_sequence):
            activate_easter_egg()
            konami_index = 0
    else:
        konami_index = 0

def activate_easter_egg():
    """
    Activates the hidden visual mode.
    """
    container.configure(bg="#ff69b4")  # Hot Pink
    main.configure(background="#ff69b4")
    result_var.set("🎮 EASTER EGG ACTIVATED! 🎮")
    title_label.configure(foreground="#ffff00")

def calculate():
    """
    Gets input, runs logic, and updates UI.
    """
    name1 = entry1.get()
    name2 = entry2.get()
    
    # Run the external logic function
    result = erev_taki(name1, name2)
    result_var.set(result)

    # Update styling based on result
    if result.startswith("not"):
        entry1.configure(style="Error.TEntry")
        entry2.configure(style="Error.TEntry")
    else:
        entry1.configure(style="Success.TEntry")
        entry2.configure(style="Success.TEntry")

def reset_entry_styles(event=None):
    """
    Resets input fields to default color when typing.
    """
    entry1.configure(style="Colored.TEntry")
    entry2.configure(style="Colored.TEntry")

# --- Main Program Execution ---

root = tk.Tk()

# 1. Hide the main window immediately
root.withdraw() 

# 2. Show the explanation popup 
# (The code pauses here until the user clicks OK)
show_explanation()

# 3. Reveal the main window again
root.deiconify()

# --- GUI Setup & Layout ---

root.title("The Erev Taki Calculator")
root.geometry("1080x700")
root.resizable(False, False)

style = ttk.Style(root)
style.theme_use("clam")

# Define Styles
style.configure("Colored.TEntry", fieldbackground="#f7fbfc", foreground="black")
style.configure("Error.TEntry", fieldbackground="#7a0d21", foreground="white")
style.configure("Success.TEntry", fieldbackground="#1aa135", foreground="white")
style.configure("Colored.TLabel", background="#97ebf0", foreground="black")

# Main Container (using tk.Frame for reliable background color)
container = tk.Frame(root, bg="#9ebde3")
container.pack(fill="both", expand=True)

# Content Frame
main = ttk.Frame(container, padding=20)
main.pack()

# Widgets
title_font = font.Font(size=16, weight="bold")
title_label = ttk.Label(main, text="The Erev Taki calculator", font=title_font)
title_label.grid(row=0, column=0, columnspan=2, pady=(0, 15))

ttk.Label(main, text="Name 1").grid(row=1, column=0, sticky="w", pady=5)
entry1 = ttk.Entry(main, width=25, style="Colored.TEntry")
entry1.grid(row=1, column=1, pady=5)

ttk.Label(main, text="Name 2").grid(row=2, column=0, sticky="w", pady=5)
entry2 = ttk.Entry(main, width=25, style="Colored.TEntry")
entry2.grid(row=2, column=1, pady=5)

ttk.Button(main, text="Calculate", command=calculate).grid(
    row=3, column=0, columnspan=2, pady=15, sticky="ew"
)
ttk.Button(main, text="Reload Explanation", command=show_explanation).grid(
    row=5, column=0, columnspan=3, pady=5, sticky="ew"
)
ttk.Button(main, text="exit", command=root.destroy).grid(
    row=6, column=0, columnspan=3, pady=5, sticky="ew"
)
result_var = tk.StringVar(value="")
ttk.Label(main, text="Result:").grid(row=4, column=0, sticky="w")
ttk.Label(main, textvariable=result_var, font=("Segoe UI", 11, "bold")).grid(
    row=4, column=1, sticky="w"
)

main.columnconfigure(1, weight=1)

# Event Bindings
root.bind("<Return>", lambda event: calculate())
root.bind("<KeyPress>", check_konami_code)
entry1.bind("<KeyRelease>", reset_entry_styles)
entry2.bind("<KeyRelease>", reset_entry_styles)
entry1.focus()

# --- Final Step ---
# This MUST be the last line of the file.
root.mainloop()