from PIL import Image
from customtkinter import *
from tkinter import messagebox


def login():
    if usernameEntry.get() == '' or passwordEntry.get() == '':
        messagebox.showerror('Error', 'All fields are required', parent=root)
    elif usernameEntry.get() == 'imhoney' and passwordEntry.get() == 'imhoney':
            messagebox.showinfo('Success', 'Login successful', parent=root)
            root.destroy()
            import ems
    else:
        messagebox.showerror('Error', 'Invalid username or password', parent=root)

        


root = CTk()
root.geometry('930x478')
root.resizable(False, False)
root.title('LOGIN')
image = CTkImage(Image.open('D:\\NAM BA\\Python\\StudentManagement2\\img\\login.jpg'), size=(930, 478))
imageLabel = CTkLabel(root, image=image,text='')
imageLabel.place(x=0, y=0)

# headingLabel =CTkLabel(root,text='Employee Management System',bg_color='#FAFAFA', font=('Goudy Old Style',20), text_color='dark blue')
# headingLabel.place(x=20, y=100)


usernameEntry = CTkEntry(root, placeholder_text='Username',width=180)
usernameEntry.place(y=200, x=300)

passwordEntry = CTkEntry(root, placeholder_text='Password',width=180 , show='*')
passwordEntry.place(y=250, x=300)

loginButton = CTkButton(root, text='Login', command=login)
loginButton.place(y=300, x=300)






root.mainloop()