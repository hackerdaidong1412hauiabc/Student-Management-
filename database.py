import pymysql
from tkinter import messagebox



def connect_database():
    global mycursor,connection
    try:
        connection = pymysql.connect(
        host='localhost',    # hoặc IP máy chủ MySQL
        user='root',         # thay thế bằng tên người dùng MySQL của bạn
        password='phonghththt12', # thay thế bằng mật khẩu MySQL của bạn
        database='employee_data', # tên cơ sở dữ liệu bạn muốn kết nối
)
        mycursor=connection.cursor()
        print('connected')
    except:
        messagebox.showerror('error','Something went wrong')
        
        

    # mycursor.execute("CREATE DATA IF NOT EXISTS data Id VARCHAR(20), Name NVARCHAR(50), Phone VARCHAR(20), Role VARCHAR(50), Gender NVARCHAR(20), Salary DECIMAL(20,2)")

def insert(id, name, phone, role, gender, salary):
    mycursor.execute('INSERT INTO data VALUES (%s, %s, %s, %s, %s, %s)', (id, name, phone, role, gender, salary))
    connection.commit()
    
    
def id_exists(id):
    mycursor.execute('SELECT COUNT(*) FROM data WHERE id = %s', id)
    result = mycursor.fetchone() # returns a tuple 1 hàng dữ liệu
    return result[0]>0

def fetch_employees():
    mycursor.execute('SELECT * FROM data')
    result = mycursor.fetchall()
    return result

def update(id, name, phone, role, gender, salary):
    mycursor.execute('UPDATE data SET name = %s, phone = %s, role = %s, gender = %s, salary = %s WHERE id = %s', (name, phone, role, gender, salary, id))
    connection.commit()
    

def delete(id):
    mycursor.execute('DELETE FROM data WHERE id = %s', id)
    connection.commit()
    
def search(option, value):
    mycursor.execute(f'SELECT * FROM data WHERE {option} = %s', value)
    result = mycursor.fetchall()
    return result


connect_database()
    
# DELETE FROM data WHERE id = '1'