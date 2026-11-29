# DOENST WORK FOR NOW

# from tkinter import Tk, Canvas, PhotoImage

# def animate():
#     global dy, dx
#     cords = canvas.coords(ball)
#     if cords[3] > 400:
#         dy = -dy
#     if cords[2] > 600:
#         dx = -dx
#     if cords[1] < 0:
#         dy = -dy
#     if cords[0] < 0:
#         dx = -dx
#     print(cords)
#     canvas.move(ball, dx, dy)
#     window.after(10, animate)
#     # with open("week8/practice/ball.csv", "a") as file:
#     #     file.write(str(cords) + "\n")

# window = Tk()
# window.title(f"{__name__}")
# # window.geometry("600x400")

# # canvas = Canvas(window, width=500, height=500, bg='blue')
# canvas = Canvas(window, width=600, height=400, bg='white')
# canvas.pack()
# img = PhotoImage(file="week8/practice/randomimg.png")
# ball = canvas.create_image(10, 10, image=img)
# dx = 3
# dy = 2

# animate()

# window.mainloop()