from PIL import Image
from customtkinter import *
from tkinter import messagebox
from course_management import CourseManagement
from diemso_management import StudentApp
import tkinter as tk


class LoginSystem:
    def __init__(self):
        self.window_size = "930x478"
        self.image_path = "D:\\StudentManagement2\\img\\login.jpg"
        self.credentials = {
            "username": "imhoney",
            "password": "imhoney"
        }

        self.root = self.setup_window()
        self.setup_ui()

    def setup_window(self):
        root = CTk()
        root.geometry(self.window_size)
        root.resizable(False, False)
        root.title('LOGIN')
        return root

    def login(self):
        """Xử lý đăng nhập"""
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror('Error', 'All fields are required', parent=self.root)
        elif username == self.credentials["username"] and password == self.credentials["password"]:
            messagebox.showinfo('Success', 'Login successful', parent=self.root)
            self.root.destroy()  # Đóng cửa sổ đăng nhập
            HomePage().run()  # Mở trang HomePage sau khi đăng nhập thành công
        else:
            messagebox.showerror('Error', 'Invalid username or password', parent=self.root)

    def setup_ui(self):
        # Background image
        image = CTkImage(Image.open(self.image_path), size=(930, 478))
        self.image_label = CTkLabel(self.root, image=image, text='')
        self.image_label.place(x=0, y=0)

        # Login elements
        self.username_entry = CTkEntry(self.root, placeholder_text='Username', width=180)
        self.username_entry.place(y=200, x=300)

        self.password_entry = CTkEntry(self.root, placeholder_text='Password', width=180, show='*')
        self.password_entry.place(y=250, x=300)

        self.login_button = CTkButton(self.root, text='Login', command=self.login)
        self.login_button.place(y=300, x=300)

    def run(self):
        self.root.mainloop()


# Thêm lớp HomePage để cập nhật tính năng
class HomePage:
    def __init__(self):
        self.window = CTk()
        self.window.geometry("500x300")
        self.window.title("Home Page")
        self.setup_ui()

    def setup_ui(self):
        student_button = CTkButton(self.window, text="Quản lý sinh viên", command=self.open_student_management, width=200)
        student_button.pack(pady=20)

        course_button = CTkButton(self.window, text="Quản lý khóa học", command=self.open_course_management, width=200)
        course_button.pack(pady=20)
        course_button = CTkButton(self.window, text="Quản lý điểm số", command=self.open_score_management, width=200)
        course_button.pack(pady=20)

    def open_student_management(self):
        """Mở trang quản lý sinh viên khi nhấn nút"""
        self.window.destroy() 
        import ems  
    def open_score_management(self):
        self.window.destroy()
        root = tk.Tk()
        root.geometry("800x650")
        StudentApp(root).run()
    def open_course_management(self):
        """Mở trang quản lý khóa học khi nhấn nút"""
        self.window.destroy()
        CourseManagement().run()  

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
        app = LoginSystem()
        app.run()
