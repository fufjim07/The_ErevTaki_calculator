import tkinter as tk
from tkinter import ttk, font, messagebox

def show_explanation():
    
    str0 = "Welcome to the Erev Taki software.\nThis software allows you to check if two people are members of the Erev Taki group and see what activities they are involved in together.\n\n"
    str1 = "Please press OK to exit this explanation window and continue to the main program."
    
    full_text = str0 + str1
    
    messagebox.showinfo("Welcome to Erev Taki", full_text)
