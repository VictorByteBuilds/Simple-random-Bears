import tkinter as tk
import random
from tkinter import filedialog

window = tk.Tk()
window.title("I like bears")
window.geometry("600x600")
tk.Label(window,  text = "Choose a Random Bear", font=("Arial", 20), fg = "purple").pack(pady = 100)
output = tk.Label(window, text = "", font=("Serif", 20), fg = "blue")
output.pack(pady = 25)
bear_image = None
image_Label = tk.Label(window)
image_Label.pack(pady = 10)


def random_bear():
    Bear = int((random.random() * 5) + 1)
    if Bear == 1:
        output.config(text = "GRIZZLY BEAR")

    elif Bear == 2:
        output.config(text = "POLAR BEAR")
    elif Bear == 3:
        output.config(text = "PANDA BEAR")
    elif  Bear == 4:
        output.config(text = "SUN BEAR")
    elif Bear == 5:
        output.config(text = "BLACK BEAR")

tk.Button(window, text = "Test your bear", command=random_bear).pack()

window.mainloop()