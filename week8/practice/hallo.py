from tkinter import Tk, Button, Entry, Label
import csv

def on_click():
    name = entry.get()
    message = "HALLO " + name + "! " + "☆*: .｡. o(≧▽≦)o .｡.:*☆"
    print(message)
    label.config(text=message)
    with open("week8/practice/hallo.csv", "a") as file:
        file.write(name + "\n")
        file.flush()

window = Tk()
window.geometry("512x512")
window.title("Hello World!")

button = Button(window, text="Click Me!", command=on_click)
button.grid(row=1, column=2)

entry = Entry(window, text="Write YOUR NAME")
entry.grid(row=2, column=3)

label = Label(window, text="Write your name below! ╰(*°▽°*)╯")
label.grid(row=0,column=0)

window.mainloop()

