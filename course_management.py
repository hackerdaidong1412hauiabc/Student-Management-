from customtkinter import *
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import database
from tkinter.ttk import Combobox  


class CourseManagement:
    def __init__(self):
        self.window = CTk()
        self.window.geometry("1600x1000")
        self.window.title("Quản lý khóa học")
        self.setup_ui()

    def setup_ui(self):
        self.tree = ttk.Treeview(self.window, columns=("ID", "Tên khóa học", "Mô tả"), show="headings", height=10)
        self.tree.heading("ID", text="ID")
        self.tree.heading("Tên khóa học", text="Tên khóa học")
        self.tree.heading("Mô tả", text="Mô tả")
        self.tree.pack(pady=20)
        self.load_courses()

        # Điều chỉnh chiều rộng của các cột
        self.tree.column("ID", width=100, anchor="center")
        self.tree.column("Tên khóa học", width=600, anchor="w")
        self.tree.column("Mô tả", width=1500, anchor="w")

        # Input fields
        self.course_name = StringVar()
        self.description = StringVar()

        CTkLabel(self.window, text="Tên khóa học:").pack()
        CTkEntry(self.window, textvariable=self.course_name, width=300).pack()

        CTkLabel(self.window, text="Mô tả:").pack()
        CTkEntry(self.window, textvariable=self.description, width=300).pack()

        CTkButton(self.window, text="Thêm khóa học", command=self.add_course).pack(pady=5)
        CTkButton(self.window, text="Sửa khóa học", command=self.update_course).pack(pady=5)
        CTkButton(self.window, text="Xóa khóa học", command=self.delete_course).pack(pady=5)

        self.search_field = StringVar()
        CTkLabel(self.window, text="Tìm kiếm khóa học:").pack()
        CTkEntry(self.window, textvariable=self.search_field, width=300).pack()
        CTkButton(self.window, text="Tìm kiếm", command=self.search_course).pack(pady=5)
        CTkButton(self.window, text="Hiển thị tất cả khóa học", command=self.load_courses).pack(pady=5)

        # Gán khóa học cho sinh viên
        self.assign_course_employee_section()

        CTkButton(self.window, text="Quay lại", command=self.go_back_to_home).pack(pady=10)

    def go_back_to_home(self):
        """Trở lại trang chủ HomePage"""
        self.window.destroy()  # Đóng trang quản lý khóa học
        from main import HomePage  # Nhập khẩu trong hàm để tránh vòng tròn
        HomePage().run() 

    def load_courses(self):
        """Loads courses into the treeview"""
        self.tree.delete(*self.tree.get_children())
        courses = database.fetch_courses()
        for course in courses:
            self.tree.insert("", END, values=course)

    def add_course(self):
        """Adds a new course to the database"""
        name = self.course_name.get()
        desc = self.description.get()
        if not name:
            messagebox.showerror("Error", "Tên khóa học không được để trống")
            return
        database.insert_course(name, desc)
        self.load_courses()
        messagebox.showinfo("Success", "Thêm khóa học thành công")

    def update_course(self):
        """Updates an existing course in the database"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Hãy chọn một khóa học để sửa")
            return
        
        course_id = self.tree.item(selected[0])["values"][0]
        name = self.course_name.get()
        desc = self.description.get()

        if not name:
            messagebox.showerror("Error", "Tên khóa học không được để trống")
            return

        # Update course in database
        database.update_course(course_id, name, desc)
        self.load_courses()
        messagebox.showinfo("Success", "Khóa học đã được sửa thành công")

    def delete_course(self):
        """Deletes the selected course"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Hãy chọn một khóa học để xóa")
            return
        course_id = self.tree.item(selected[0])["values"][0]

        # Xóa các bản ghi phụ thuộc trong bảng employee_courses
        database.delete_course_references(course_id)

        # Xóa khóa học trong bảng courses
        database.delete_course(course_id)

        self.load_courses()
        messagebox.showinfo("Success", "Xóa khóa học thành công")



    def search_course(self):
        """Searches for courses by name or description"""
        search_value = self.search_field.get()
        if not search_value:
            messagebox.showerror("Error", "Vui lòng nhập từ khóa tìm kiếm")
            return
        

        courses = database.search_courses(search_value)
        self.tree.delete(*self.tree.get_children())  
        for course in courses:
            self.tree.insert("", END, values=course)

    def assign_course_employee_section(self):
        """Tạo giao diện gán khóa học cho sinh viên"""
        CTkLabel(self.window, text="Gán khóa học cho sinh viên:").pack(pady=10)

        self.employee_id = StringVar()
        CTkLabel(self.window, text="Mã sinh viên:").pack()
        CTkEntry(self.window, textvariable=self.employee_id, width=300).pack()

        self.course_dropdown = Combobox(self.window)
        self.course_dropdown["values"] = [course[1] for course in database.fetch_courses()]
        self.course_dropdown.pack(pady=10)


        CTkButton(self.window, text="Đăng ký khóa học", command=self.assign_course).pack(pady=5)

    def assign_course(self):
        """Gán khóa học cho sinh viên"""
        employee_id = self.employee_id.get()
        course_name = self.course_dropdown.get()

        if not employee_id or not course_name:
            messagebox.showerror("Error", "Cần điền đủ thông tin")
            return

        # Fetch course id based on course name
        course_id = next((course[0] for course in database.fetch_courses() if course[1] == course_name), None)

        if not course_id:
            messagebox.showerror("Error", "Khóa học không tồn tại")
            return

        # Gán khóa học cho nhân viên
        database.assign_course_to_employee(employee_id, course_id)
        messagebox.showinfo("Success", "Khóa học đã được gán cho sinh viên")

    def run(self):
        self.window.mainloop()
