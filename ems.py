from customtkinter import *
from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from tkinter.ttk import Combobox
from tkinter import messagebox
from PIL import Image, ImageTk
from datetime import date
import os
import openpyxl
import xlrd
from openpyxl import Workbook
import pathlib
import database
from main import HomePage


def upload_image():
    global filename
    global img
    filename=filedialog.askopenfilename(initialdir=os.getcwd(),
                                        title="Select image file", 
                                        filetypes=(("png files","*.png"),
                                                   ("jpg files","*.jpg"),
                                                   ("all files","*.*")))
    
    show_image(filename)

def search_employee():
    if searchEntry.get() == '':
        
        messagebox.showerror('Error', 'Please enter an ID or name', parent=window)    
        
    elif searchBox.get() == 'Enter value':
        
        messagebox.showerror('Error', 'Please enter an ID or name', parent=window)    
        
    else:
        
        searched_data = database.search(searchBox.get(),searchEntry.get())
        
        tree.delete(*tree.get_children())
        
        for index, item in enumerate(searched_data):
            
            if index % 2 == 0:
                
                tree.insert("", END, values=item, tags=('evenrow',))  # Hàng chẵn
                
            else:
                
                tree.insert("", END, values=item, tags=('oddrow',))
                
        # for employee in searched_data:
        #     tree.insert('', END, values=employee)

    

def delete_employee():
    if not selected_item_save:
        
        messagebox.showerror('Error', 'Please select an employee to delete', parent=window)
        
    else:
        
        database.delete(selected_item_save[0])
        
        treeview_data()
        
        messagebox.showinfo('Success', 'Employee deleted successfully', parent=window)
        
        clear()


def update_employee():
    if not selected_item_save:
        
        messagebox.showerror('Error', 'Please select an employee to update', parent=window)
        
    else:
        
        database.update(idEntry.get(), 
                        nameEntry.get(),
                        phoneEntry.get(), 
                        roleBox.get(),
                        genderBox.get(), 
                        salaryEntry.get())
        
        treeview_data()
        
        try:
            img.save("D:\\StudentManagement2\\img\\"+ idEntry.get() +".png")
            
            messagebox.showinfo("Success","Image saved")
            
        except:
            pass
        
        messagebox.showinfo('Success', 'Employee updated successfully', parent=window)
        clear()
        
        
selected_item_save = None
def selection(event):
    
    global selected_item_save
    
    selected_item = tree.selection()
    
    print(selected_item)
    
    if selected_item:
        
        row = tree.item(selected_item)['values']
        selected_item_save = tree.item(selected_item)['values']
        clear()
        
        print(row)
        
        
        
        idEntry.insert(0, row[0])
        nameEntry.insert(0, row[1])
        phoneEntry.insert(0, row[2])
        roleBox.set(row[3])
        genderBox.set(row[4])
        salaryEntry.insert(0, row[5])
        
        try : 
            show_image('D:\\StudentManagement2\\img\\' + idEntry.get() + '.png')
        except:
            pass
        
        tree.selection_remove(selected_item)
        
    print(selected_item_save)
    

    
def clear():
    idEntry.delete(0, END)
    nameEntry.delete(0, END)
    phoneEntry.delete(0, END)
    salaryEntry.delete(0, END)
    roleBox.set("(none)")
    genderBox.set("(none)")
    show_image('D:\\StudentManagement2\\img\\default.png')
    

def treeview_data():
    
    employees = database.fetch_employees()
    tree.delete(*tree.get_children())
    # for employee in employees:
    #     tree.insert('', END, values=employee)
    for index, item in enumerate(employees):
        if index % 2 == 0:
            tree.insert("", 
                        END, 
                        values=item, 
                        tags=('evenrow',))  # Hàng chẵn
        else:
            tree.insert("", 
                        END, 
                        values=item, 
                        tags=('oddrow',))
    
    
def show():
    treeview_data()
    # for index, item in enumerate(data):
    #     if index % 2 == 0:
    #         tree.insert("", tk.END, values=item, tags=('evenrow',))  # Hàng chẵn
    #     else:
    #         tree.insert("", tk.END, values=item, tags=('oddrow',))  # Hàng lẻ

def add_employee():
    if idEntry.get()=='' or nameEntry.get()=='' or phoneEntry.get()=='' or roleBox.get()=='(none)' or genderBox.get()=='(none)' or salaryEntry.get()=='':
        messagebox.showerror('Error', 'All fields are required', parent=window)
    elif database.id_exists(idEntry.get()):
        messagebox.showerror('Error', 'ID already exists', parent=window)
    else:
        database.insert(idEntry.get(), nameEntry.get(),phoneEntry.get(), roleBox.get(),genderBox.get(), salaryEntry.get())
        treeview_data()
        try:
            img.save("D:\\StudentManagement2\\img\\"+ idEntry.get() +".png")
            messagebox.showinfo("Success","Image saved")
        except:
            pass
            
        messagebox.showinfo('Success', 'Employee added successfully', parent=window)
        clear()
        
def show_image(file_name): # no usage
    # global filename
    global img
    img = Image.open(file_name)

    # Thay đổi kích thước hình ảnh
    resized_image = img.resize((150, 150))

    # Chuyển đổi hình ảnh đã resize sang định dạng mà Tkinter hiểu
    photo2 = ImageTk.PhotoImage(resized_image)
    
    lbl.config(image=photo2)
    lbl.image=photo2

def go_back_to_home():
        """Trở lại trang chủ HomePage"""
        window.destroy()  # Đóng trang quản lý sinh viên
        from main import HomePage  # Nhập khẩu trong hàm để tránh vòng tròn
        HomePage().run() 

window = CTk()
window.geometry("1140x480+100+100")
window.resizable(False, False)
window.title("Management System")
# window.configure(fg_color="#BBF29D")
# logo=CTkImage(Image.open("D:\\NAM BA\\Python\\StudentManagement2\\img\\ems1.jpg"), size=(930, 158))
# logoLabel=CTkLabel(window,image=logo,text="")
# logoLabel.grid(row=0,column=0,columnspan=2)


#------------------------------------------Left Top Frame - Image -------------------------------------
iframe = CTkFrame(window, 
                  width=310, 
                  height=150)
iframe.place(x=0,y=0)

f = CTkFrame(iframe ,
             width=150, 
             height=150, 
             border_width=1)
f.place(x=80,y=0)

# Mở hình ảnh bằng Pillow
img = Image.open('D:\\StudentManagement2\\img\\default.png')

# Thay đổi kích thước hình ảnh
resized_image = img.resize((150, 150))

# Chuyển đổi hình ảnh đã resize sang định dạng mà Tkinter hiểu
photo2 = ImageTk.PhotoImage(resized_image)

# Hiển thị hình ảnh trong Label
lbl = Label(f, image=photo2)
lbl.place(x=0, y=0)

# # img = PhotoImage(file='D:\\NAM BA\\Python\\StudentManagement2\\img\\default.png')
# img=(Image.open('D:\\NAM BA\\Python\\StudentManagement2\\img\\default.png'))


# lbl=Label(f,image=img)
# lbl.place(x=0,y=0)

# resiszed_image=img.resize((200,200))
# photo2=ImageTk.PhotoImage(resiszed_image)
# lbl.config(image=photo2)
# lbl.image=photo2


#----------------------------------------Left Bottom Frame----------------------------------------

leftFrame = CTkFrame(window,
                     width=310, 
                     height=330, 
                     border_width=1) #, corner_radius=10

leftFrame.place(x=0,y=150)


idLabel = CTkLabel(leftFrame, 
                   text="ID : ", 
                   font=('arial',18,'bold'))
idLabel.place(x=25,y=25)

id = StringVar()
idEntry = CTkEntry(leftFrame,
                   textvariable=id,
                   font=('arial',15,'bold'),width=160)

idEntry.place(x=125,y=25)


nameLabel = CTkLabel(leftFrame, 
                     text="Name : ", 
                     font=('arial',18,'bold'))
nameLabel.place(x=25,y=75)

name = StringVar()
nameEntry = CTkEntry(leftFrame,
                     textvariable=name,
                     font=('arial',15,'bold'),width=160)
nameEntry.place(x=125,y=75)


phoneLabel = CTkLabel(leftFrame, 
                      text="Phone :", 
                      font=('arial',18,'bold'))
phoneLabel.place(x=25,y=125)

phone = StringVar()
phoneEntry = CTkEntry(leftFrame,
                      textvariable=phone,
                      font=('arial',15,'bold'),width=160)
phoneEntry.place(x=125,y=125)


roleLabel = CTkLabel(leftFrame, 
                     text="Role", 
                     font=('arial',18,'bold'))
roleLabel.place(x=25,y=175)

role_options = ["Admin", "Engineer", "Manager", "Fresher", "Intern"]
roleBox=CTkComboBox(leftFrame,
                    values=role_options,
                    width=160,
                    font=('arial',15,'bold'),
                    state="readonly")
roleBox.place(x=125,y=175)
# roleBox.set(role_options[0])
roleBox.set("(none)")


genderLabel = CTkLabel(leftFrame, 
                       text="Gender", 
                       font=('arial',18,'bold'))
genderLabel.place(x=25,y=225)

gender_options = ["Male", "Female"]
genderBox=CTkComboBox(leftFrame,
                      values=gender_options,
                      width=160,
                      font=('arial',15,'bold'),
                      state="readonly")
genderBox.place(x=125,y=225)
genderBox.set("(none)")


salaryLabel = CTkLabel(leftFrame, 
                       text="Salary", 
                       font=('arial',18,'bold'))
salaryLabel.place(x=25,y=275)

salary = StringVar()
salaryEntry = CTkEntry(leftFrame, 
                       textvariable=salary,
                       font=('arial',15,'bold'),
                       width=160)
salaryEntry.place(x=125,y=275)






# #----------------------------------------Right Frame 1----------------------------------------

rightFrame = CTkFrame(window,
                      width=620, 
                      height=480,
                      border_width=1)
rightFrame.place(x=310,y=0)


search_options=["Id","Name","Phone","Role","Gender","Salary"]
searchBox=CTkComboBox(rightFrame,
                      values=search_options,
                      state="readonly")
searchBox.place(x=25,y=25)
searchBox.set('Search by')

searchEntry=CTkEntry(rightFrame,
                     font=('arial',15,'bold'),
                     width=200)
searchEntry.place(x=175,y=25)


searchButton=CTkButton(rightFrame,
                       text="Search",
                       font=('arial',15,'bold'),
                       width=100,
                       command=search_employee)
searchButton.place(x=385,y=25)

showAllButton=CTkButton(rightFrame,
                        text="Show All",
                        font=('arial',15,'bold'),
                        width=100,command=show)
showAllButton.place(x=495,y=25)


tree=ttk.Treeview(rightFrame,
                  height=10,
                  selectmode="extended",
                  show="headings")
tree.place(x=25,y=75)
tree['columns']=('Id','Name','Phone','Role','Gender','Salary')



tree.heading('Id',text="ID")
tree.heading('Name',text="Name")
tree.heading('Phone',text="Phone")
tree.heading('Role',text="Role")
tree.heading('Gender',text="Gender")
tree.heading('Salary',text="Salary")



tree.config(show='headings')

tree.column('Id',width=50)
tree.column('Name',width=100)
tree.column('Phone',width=100)
tree.column('Role',width=100)
tree.column('Gender',width=100)
tree.column('Salary',width=100)


# Tạo thanh cuộn dọc
v_scrollbar = ttk.Scrollbar(rightFrame, orient="vertical")
v_scrollbar.place(x=577,y=75,height=325)
tree.configure(yscrollcommand=v_scrollbar.set)


# Tạo thanh cuộn ngang
# h_scrollbar = ttk.Scrollbar(rightFrame, orient="horizontal")
# h_scrollbar.place(x=25,y=402,width=550)
# tree.configure(xscrollcommand=h_scrollbar.set)


# Gán thanh cuộn cho Treeview
v_scrollbar.config(command=tree.yview)
# h_scrollbar.config(command=tree.xview)


style = ttk.Style()
style.configure("Treeview.Heading", font=('arial',12,'bold'))
style.configure('Treeview',font=('arial',10,'bold'),rowheight=30)

tree.tag_configure('oddrow', background='lightblue')  # Hàng lẻ
tree.tag_configure('evenrow', background='white')  # Hàng chẵn





# ----------------------------------------Right Frame 2 - Button Frame----------------------------------------
buttonFrame = CTkFrame(window,
                       width=210, 
                       height=480,
                       border_width=1)
buttonFrame.place(x=930,y=0)

uploadButton=CTkButton(buttonFrame,
                       text="Upload Image",
                       font=('arial',15,'bold'),
                       width=175,corner_radius=15,
                       command=upload_image)
uploadButton.place(x=15,y=10)

addButton=CTkButton(buttonFrame,
                    text="Add",
                    font=('arial',15,'bold'),
                    width=175,corner_radius=15,
                    command=add_employee)
addButton.place(x=15,y=60)

updateButton=CTkButton(buttonFrame,
                       text="Update",
                       font=('arial',15,'bold'),
                       width=175,
                       corner_radius=15,
                       command=update_employee)
updateButton.place(x=15,y=110)

deleteButton=CTkButton(buttonFrame,
                       text="Delete",
                       font=('arial',15,'bold'),
                       width=175,
                       corner_radius=15,
                       command=delete_employee)
deleteButton.place(x=15,y=160)

clearButton=CTkButton(buttonFrame,
                      text="Clear",
                      font=('arial',15,'bold'),
                      width=175,
                      corner_radius=15,
                      command=clear)
clearButton.place(x=15,y=210)

backButton=CTkButton(buttonFrame,
                     text="Back",
                     font=('arial',15,'bold'),
                     width=175,
                     corner_radius=15,
                     command=go_back_to_home)
backButton.place(x=15,y=260)

# Đọc danh sách khóa học đã đăng ký của sinh viên
def show_registered_courses():
    """Hiển thị danh sách khóa học đã đăng ký của sinh viên được chọn"""
    if not selected_item_save:
        messagebox.showerror('Error', 'Please select a student first', parent=window)
        return

    student_id = selected_item_save[0]  

    courses = database.get_courses_for_employee(student_id)

    # Tạo cửa sổ mới hiển thị khóa học đã đăng ký
    top = Toplevel(window)
    top.geometry("400x300")
    top.title("Khóa học đã đăng ký")

    # Tạo Treeview để hiển thị danh sách khóa học
    course_tree = ttk.Treeview(top, columns=("ID", "Tên khóa học", "Mô tả"), show="headings")
    course_tree.heading("ID", text="ID")
    course_tree.heading("Tên khóa học", text="Tên khóa học")
    course_tree.heading("Mô tả", text="Mô tả")
    course_tree.pack(pady=20)

    course_tree.column("ID", width=50, anchor="center")
    course_tree.column("Tên khóa học", width=600, anchor="w")
    course_tree.column("Mô tả", width=1500, anchor="w")  

    # Hiển thị danh sách khóa học đã đăng ký
    for course in courses:
        course_tree.insert("", END, values=course)

    # Thêm nút đóng cửa sổ
    CTkButton(top, text="Đóng", command=top.destroy).pack(pady=10)

courseButton = CTkButton(buttonFrame,
                         text="Khóa học đã đăng ký",
                         font=('arial', 15, 'bold'),
                         width=175,
                         corner_radius=15,
                         command=show_registered_courses)
courseButton.place(x=15, y=310)



window.bind('<ButtonRelease>',selection)

window.mainloop()


