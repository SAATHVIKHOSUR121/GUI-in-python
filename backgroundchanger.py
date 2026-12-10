from tkinter import *
import random
colors = [
    "red",
    "blue",
    "green",
    "yellow",
    "orange",
    "purple",
    "pink",
    "black",
    "white",
    "gray",
    "brown",
    "cyan",
    "magenta",
    "gold",
    "silver",
    "navy",
    "lime",
    "coral",
    "tomato",
    "turquoise"
]
startingscreen = Tk()
startingscreen.geometry("400x400")
startingscreen.configure(bg = "light blue")
def coloring():
    choice = random.choice(colors)
    startingscreen.configure(bg = choice)
    introduction.configure(text= choice)
introduction = Label(startingscreen, text = "THIS IS A TEST")
introduction.place(x = 150, y = 180)

button = Button(startingscreen, text = "CLICK ME", command=coloring)
button.place(x = 160, y = 250)

startingscreen.mainloop()