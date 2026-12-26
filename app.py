import tkinter as tk
import name_gen as ng

def on_click():
    name_label.config(text = ng.gen_name(), bg = "pink")
    name_label.pack(pady = 20)

root = tk.Tk()
root.title("Random Name Generator")
root.geometry("426x240")

title = tk.Label(root, text = "Click to Generate a Name\n")
title.pack()

gen_btn = tk.Button(
    root, 
    text = "Generate Name",
    command = on_click
)
gen_btn.pack()

name_label = tk.Label(
    root
)

root.mainloop()