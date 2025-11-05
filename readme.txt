pip install pathlib
pip install openyxl
//pip install xlrd    
//pip install pillow
pip install mysql-connector-python
pip install customtkinter

change the connection detail 



tạo cơ sở dữ liệu:
Truy cập ứng dụng mysql trên máy tính hoặc enable Apache và Mysql trên Xampp sau đó paste các lệnh truy vấn sau:

Tạo csdl "employee_data"

// Tạo bảng data
CREATE TABLE IF NOT EXISTS data (
    id VARCHAR(20) PRIMARY KEY,
    name VARCHAR(100),
    phone VARCHAR(20),
    role VARCHAR(50),
    gender VARCHAR(20),
    salary DECIMAL(10,2)
);


// Tạo bảng courses

CREATE TABLE IF NOT EXISTS courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    course_name VARCHAR(100),
    description TEXT
);


// Dữ liệu mẫu cho bảng courses

INSERT INTO courses (course_name, description) 
VALUES 
('Python for Beginners', 'A basic course to learn Python programming language, ideal for beginners.'),
('Web Development with HTML/CSS', 'Learn how to build modern websites using HTML and CSS.'),
('Introduction to Machine Learning', 'An introductory course to machine learning concepts and algorithms.'),
('Data Science with Python', 'A course focused on data analysis and manipulation using Python and libraries like Pandas and NumPy.'),
('JavaScript for Web Development', 'Learn how to add interactivity to websites using JavaScript and its popular frameworks like React.');


// Dữ liệu mẫu cho bảng Data

INSERT INTO data (id, name, phone, role, gender, salary) VALUES
    ('001', 'Nguyen Thi Mai', '0123456789', 'Manager', 'Female', 15000.00),
    ('002', 'Tran Minh Tu', '0987654321', 'Staff', 'Male', 8000.50),
    ('003', 'Le Hoang Nam', '0912345678', 'Staff', 'Male', 7500.00),
    ('004', 'Phan Thi Lan', '0934567890', 'Admin', 'Female', 20000.00),
    ('005', 'Vu Minh Tuan', '0901234567', 'Staff', 'Male', 7000.75),
    ('006', 'Hoang Thu Trang', '0945678901', 'Manager', 'Female', 16000.00),
    ('007', 'Do Thi Bao', '0923456789', 'Staff', 'Female', 7200.00),
    ('008', 'Nguyen Anh Tu', '0919876543', 'Admin', 'Male', 22000.00);
