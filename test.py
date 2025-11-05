from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Bai tap tkinter")
root.geometry('400x200')

def click():
    
    pass

btn = Button(root,
             text='Click vao day',
            #  width=10,
            #  height=2,
             command=click)
btn.place(x=150,y=25)

label = Label(root,
              text='Nhap ten cua ban:')
label.place(x=50,y=75)

entry = Entry(root,
              width=30)
entry.place(x=170,y=75)

root.mainloop()