from tkinter import *
from tkinter import messagebox
window=Tk()
window.title("event handler")
window.geometry("400x400")

def handle_key_press(event):
    print(event.char)

window.bind("<Key>",handle_key_press)

def msg():
    messagebox.showwarning("!ALERT!","!VIRUS FOUND!")
btn=Button(text="click me",command=msg)
btn.pack()
window.mainloop()





