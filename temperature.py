from tkinter import *
startingscreen = Tk()
startingscreen.geometry('300x300')
startingscreen.configure(bg = 'light green')
def converter():
    celcius = int(enter.get())
    celcius = (celcius * 9  / 5) + 32
    answer.configure(text= "temerature in fehernheit "+str(celcius))
title = Label(startingscreen, text = "celcius to fahernheit")
title.place(x = 50,y = 50)
asker = Label(startingscreen, text= "enter temerature in celcius = ")
asker.place(x = 50, y = 90)
enter = Entry(startingscreen, width=8)
enter.place(x = 215, y = 90)
answer = Label(startingscreen, text= "temperature in fahernheit ")
answer.place(x = 50, y = 130)
convert = Button(startingscreen, text= "convert", width=13, command = converter)
convert.place(x = 50, y = 170)

















startingscreen.mainloop()
