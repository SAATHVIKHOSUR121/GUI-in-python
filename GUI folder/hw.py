from tkinter import *


startingscreen = Tk()
startingscreen.geometry("400x400")
startingscreen.configure(bg = "light blue")
def red():
   startingscreen.configure(bg = "red")
   introduction.configure(text = "RED")

def green():
   startingscreen.configure(bg="green")
   introduction.configure(text='GREEN')

def blue():
   startingscreen.configure(bg="blue")
   introduction.configure(text='BLUE')


introduction = Label(startingscreen, text = "THIS IS A TEST")
introduction.place(x = 150, y = 180)

button_red = Button(startingscreen, text = "RED", command=red)
button_green = Button(startingscreen, text = "GREEN", command=green)
button_blue = Button(startingscreen, text = "BLUE", command=blue)
button_red.place(x = 160, y = 250)
button_green.place(x = 200, y = 250)
button_blue.place(x = 110, y = 250)

startingscreen.mainloop()