import tkinter as tk
from tkinter import messagebox
import mysql.connector


class StudentManager:
    def __init__(self):
        
        self.conn = mysql.connector.connect(
            host="localhost",  
            user="root",       
            password="",       
            database="employee_data"
        )
        self.cursor = self.conn.cursor()

    def add_student(self, student_id, avg_score):
        """Thêm sinh viên vào cơ sở dữ liệu"""
        b=True
        querygoi="SELECT * FROM diemso"
        self.cursor.execute(querygoi)
        data=self.cursor.fetchall()
        for i in data:
            if student_id in i:
                b=False
                messagebox.showerror("Loi","Sinh vien da co diem")
                break
        if b:
            query = "INSERT INTO diemso (diem, diemso_id_sinhvien) VALUES (%s, %s)"
            self.cursor.execute(query, (avg_score, student_id))
            self.conn.commit()
        

    def edit_student(self, student_id, avg_score):
        """Sửa thông tin sinh viên"""
        query = "UPDATE diemso SET diem=%s WHERE diemso_id_sinhvien=%s"
        self.cursor.execute(query, (avg_score, student_id))
        self.conn.commit()

    def delete_student(self, student_id):
        """Xoá sinh viên khỏi cơ sở dữ liệu"""
        query = "DELETE FROM diemso WHERE diemso_id_sinhvien=%s"
        self.cursor.execute(query, (student_id,))
        self.conn.commit()

    def get_all_students(self):
        """Lấy danh sách tất cả sinh viên"""
        query = "SELECT data.id, data.name, diemso.diem FROM diemso JOIN data ON diemso.diemso_id_sinhvien = data.id"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def close(self):
        """Đóng kết nối cơ sở dữ liệu"""
        self.cursor.close()
        self.conn.close()



class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quản lý sinh viên")

        self.student_manager = StudentManager()
        tk.Label(text="Danh sach sinh vien").pack()
        self.listboxdssv = tk.Listbox(root, width=100, height=5, font=("Courier", 12))
        self.listboxdssv.pack(padx=20, pady=20)
        # Tạo các widget
        self.label_id = tk.Label(root, text="ID Sinh viên:")
        self.label_id.pack()

        self.entry_id = tk.Entry(root)
        self.entry_id.pack()

        self.label_score = tk.Label(root, text="Điểm trung bình:")
        self.label_score.pack()

        self.entry_score = tk.Entry(root)
        self.entry_score.pack()

        # Tạo listbox để hiển thị danh sách sinh viên
        self.listbox = tk.Listbox(root, width=100, height=10, font=("Courier", 12))
        self.listbox.pack(padx=20, pady=20)

        # Các nút chức năng
        self.button_add = tk.Button(root, text="Thêm", width=20, command=self.add_student)
        self.button_add.pack()

        self.button_edit = tk.Button(root, text="Sửa", width=20, command=self.edit_student)
        self.button_edit.pack()

        self.button_delete = tk.Button(root, text="Xoá", width=20, command=self.delete_student)
        self.button_delete.pack()
        self.button_quaylai = tk.Button(root, text="Quay trở lại", width=20, command=self.quaylai)
        self.button_quaylai.pack()
        # Cập nhật danh sách sinh viên khi bắt đầu ứng dụng
        self.hienthidssv()
        self.update_listbox()
    def quaylai(self):
        self.root.destroy()
        from main import HomePage
        HomePage().run()
    def hienthidssv(self):
        self.student_manager.cursor.execute("SELECT data.id, data.name,diemso.diem FROM data LEFT JOIN diemso ON data.id=diemso.diemso_id_sinhvien")
        data=self.student_manager.cursor.fetchall()
        for row in data:
            row=list(row)
            if row[2]==None:
                row[2]=0
            formatted_row = f"{row[0]:<20}{row[1]:<25}{row[2]:>20.2f}"
            self.listboxdssv.insert(tk.END, formatted_row)
    def add_student(self):
        student_id = self.entry_id.get()
        avg_score = self.entry_score.get()

        if student_id and avg_score:
            self.student_manager.add_student(student_id, float(avg_score))
            self.update_listbox()
            self.clear_entries()
        else:
            messagebox.showwarning("Warning", "Vui lòng điền đầy đủ thông tin.")

    def edit_student(self):
        try:
            selected_index = self.listbox.curselection()[0]
            student_id = self.listbox.get(selected_index).split()[0]
            avg_score = self.entry_score.get()

            if avg_score:
                self.student_manager.edit_student(student_id, float(avg_score))
                self.update_listbox()
                self.clear_entries()
            else:
                messagebox.showwarning("Warning", "Vui lòng điền đầy đủ thông tin.")
        except IndexError:
            messagebox.showwarning("Warning", "Vui lòng chọn sinh viên để sửa.")

    def delete_student(self):
        try:
            selected_index = self.listbox.curselection()[0]
            student_id = self.listbox.get(selected_index).split()[0]
            self.student_manager.delete_student(student_id)
            self.update_listbox()
            self.clear_entries()
        except IndexError:
            messagebox.showwarning("Warning", "Vui lòng chọn sinh viên để xoá.")

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        students = self.student_manager.get_all_students()
        self.listbox.insert(tk.END, f"{'ID':<20}{'Name':<25}{'Diem so':>20}")
        for row in students:
            formatted_row = f"{row[0]:<20}{row[1]:<25}{row[2]:>20.2f}"
            self.listbox.insert(tk.END, formatted_row)


    def clear_entries(self):
        self.entry_id.delete(0, tk.END)
        self.entry_score.delete(0, tk.END)

    def close(self):
        self.student_manager.close()
    def run(self):
        self.root.mainloop()


# if __name__ == "__main__":
#     root = tk.Tk()
#     root.geometry("800x650")
#     app = StudentApp(root)


#     root.mainloop()