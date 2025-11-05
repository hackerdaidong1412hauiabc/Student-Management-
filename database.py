import pymysql
from tkinter import messagebox

# Biến toàn cục cho kết nối và con trỏ
connection = None
mycursor = None

def connect_database():
    """Kết nối tới cơ sở dữ liệu MySQL"""
    global mycursor, connection
    try:
        # Kết nối với cơ sở dữ liệu
        connection = pymysql.connect(
            host='localhost',
            user='root',
            database='employee_data'
        )
        mycursor = connection.cursor()
        print('Database connected!')
    except Exception as e:
        messagebox.showerror('Error', f'Something went wrong: {e}')

def ensure_connection():
    """Đảm bảo kết nối với cơ sở dữ liệu"""
    global connection, mycursor
    if not connection or not mycursor:
        print("Reconnecting to the database...")
        connect_database()  

def create_database():
    """Tạo cơ sở dữ liệu và các bảng nếu chưa tồn tại"""
    try:
        conn = pymysql.connect(
            host='localhost',
            user='root',
        )
        cursor = conn.cursor()

        # Tạo cơ sở dữ liệu nếu chưa tồn tại
        cursor.execute('CREATE DATABASE IF NOT EXISTS employee_data')
        cursor.execute('USE employee_data')

        # Tạo bảng sinh viên
        cursor.execute('''CREATE TABLE IF NOT EXISTS data (
            id VARCHAR(20) PRIMARY KEY,
            name VARCHAR(100),
            phone VARCHAR(20),
            role VARCHAR(50),
            gender VARCHAR(20),
            salary DECIMAL(10,2)
        )''')
        
        # Tạo bảng khóa học
        cursor.execute('''CREATE TABLE IF NOT EXISTS courses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            course_name VARCHAR(100),
            description TEXT
        )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS diemso (
            id_diemso INT AUTO_INCREMENT PRIMARY KEY,
            diem FLOAT,
            diemso_id_sinhvien VARCHAR(20),
            FOREIGN KEY (diemso_id_sinhvien) REFERENCES data(id)
        )''')

        # Tạo bảng liên kết khóa học và sinh viên
        cursor.execute('''CREATE TABLE IF NOT EXISTS Employee_Courses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            employee_id VARCHAR(20),
            course_id INT,
            FOREIGN KEY (employee_id) REFERENCES data(id),
            FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
        )''')

        conn.commit()
        conn.close()
        print('Database and tables created successfully')
    except Exception as e:
        messagebox.showerror('Error', f'Failed to create database: {e}')

# Các hàm CRUD cho bảng sinh viên
def insert(id, name, phone, role, gender, salary):
    """Thêm một bản ghi nhân viên mới"""
    ensure_connection()
    try:
        mycursor.execute('INSERT INTO data VALUES (%s, %s, %s, %s, %s, %s)', (id, name, phone, role, gender, salary))
        connection.commit()
    except Exception as e:
        print(f"Error inserting employee: {e}")

def id_exists(id):
    """Kiểm tra xem ID sinh viên đã tồn tại chưa"""
    ensure_connection()
    try:
        mycursor.execute('SELECT COUNT(*) FROM data WHERE id = %s', (id,))
        result = mycursor.fetchone()
        return result[0] > 0
    except Exception as e:
        print(f"Error checking ID: {e}")
        return False

def fetch_employees():
    """Lấy tất cả danh sách sinh viên"""
    ensure_connection()
    try:
        mycursor.execute('SELECT * FROM data')
        return mycursor.fetchall()
    except Exception as e:
        print(f"Error fetching employees: {e}")
        return []

def update(id, name, phone, role, gender, salary):
    """Cập nhật thông tin sinh viên"""
    ensure_connection()
    try:
        mycursor.execute('UPDATE data SET name = %s, phone = %s, role = %s, gender = %s, salary = %s WHERE id = %s',
                         (name, phone, role, gender, salary, id))
        connection.commit()
    except Exception as e:
        print(f"Error updating employee: {e}")

def delete(id):
    """Xóa sinh viên theo ID"""
    ensure_connection()
    try:
        mycursor.execute('DELETE FROM data WHERE id = %s', (id,))
        connection.commit()
    except Exception as e:
        print(f"Error deleting employee: {e}")

def search(option, value):
    """Tìm kiếm sinh viên theo tiêu chí"""
    ensure_connection()
    try:
        mycursor.execute(f'SELECT * FROM data WHERE {option} = %s', (value,))
        return mycursor.fetchall()
    except Exception as e:
        print(f"Error searching employee: {e}")
        return []

# Các hàm CRUD cho bảng khóa học
def fetch_courses():
    """Lấy danh sách khóa học"""
    ensure_connection()
    try:
        mycursor.execute('SELECT * FROM courses')
        return mycursor.fetchall()
    except Exception as e:
        print(f"Error fetching courses: {e}")
        return []

def insert_course(course_name, description):
    """Thêm khóa học mới"""
    ensure_connection()
    try:
        mycursor.execute('INSERT INTO courses (course_name, description) VALUES (%s, %s)', (course_name, description))
        connection.commit()
    except Exception as e:
        print(f"Error inserting course: {e}")

def update_course(course_id, course_name, description):
    """Cập nhật thông tin khóa học"""
    ensure_connection()
    try:
        mycursor.execute('UPDATE courses SET course_name = %s, description = %s WHERE id = %s',
                         (course_name, description, course_id))
        connection.commit()
    except Exception as e:
        print(f"Error updating course: {e}")

def delete_course(course_id):
    """Xóa khóa học"""
    ensure_connection()
    try:
        mycursor.execute('DELETE FROM courses WHERE id = %s', (course_id,))
        connection.commit()
    except Exception as e:
        print(f"Error deleting course: {e}")

def delete_course_references(course_id):
    """Xóa các bản ghi tham chiếu đến khóa học trong bảng employee_courses"""
    query = "DELETE FROM employee_courses WHERE course_id = %s"
    mycursor.execute(query, (course_id,))
    connection.commit()

def search_courses(search_value):
    """Searches for courses by name or description"""
    ensure_connection()
    try:
        query = f"SELECT * FROM courses WHERE course_name LIKE %s OR description LIKE %s"
        mycursor.execute(query, ('%' + search_value + '%', '%' + search_value + '%'))
        return mycursor.fetchall()
    except Exception as e:
        print(f"Error searching courses: {e}")
        return []

def assign_course_to_employee(employee_id, course_id):
    """Gán khóa học cho sinh viên"""
    ensure_connection()
    try:
        mycursor.execute('INSERT INTO Employee_Courses (employee_id, course_id) VALUES (%s, %s)', (employee_id, course_id))
        connection.commit()
    except Exception as e:
        print(f"Error assigning course to employee: {e}")

def get_courses_for_employee(employee_id):
    """Lấy danh sách khóa học mà sinh viên tham gia"""
    ensure_connection()
    try:
        mycursor.execute('''SELECT c.id, c.course_name, c.description FROM courses c
                            INNER JOIN Employee_Courses ec ON c.id = ec.course_id
                            WHERE ec.employee_id = %s''', (employee_id,))
        return mycursor.fetchall()
    except Exception as e:
        print(f"Error fetching courses for employee: {e}")
        return []


connect_database()
# create_database()