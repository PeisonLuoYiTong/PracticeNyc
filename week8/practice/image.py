from tkinter import Tk, Canvas, PhotoImage

window = Tk()
window.title("random")

canvas = Canvas(window, width=1000, height=500, bg='white')
canvas.pack()

img = PhotoImage(file="week8/practice/randomimg.png")
image = canvas.create_image(500, 300, image=img)

# new_window = canvas.create_window(width=300, height=500, x=50, y=50)

window.mainloop()