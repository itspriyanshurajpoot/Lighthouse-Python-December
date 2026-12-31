import mysql.connector as mcn


def createConnection():
    connection = mcn.connect(
        host="localhost",
        user="root",
        password="priyanshu",
        database="class_db"
    )

    print("Connection established successfully...")
    return connection


def createTable():
    connection = createConnection()
    cursor = connection.cursor()
    query = """
        CREATE TABLE student (
            student_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            age INT
        )
    """
    cursor.execute(query)

def insertData():
    name = input("Enter name : ")
    age = int(input("Enter age : "))
    connection = createConnection()
    cursor = connection.cursor()

    query = "INSERT INTO student (name, age) VALUES (%s, %s)"
    cursor.execute(query, (name, age))
    row = cursor.rowcount
    print(f"{row} inserted...")
    connection.commit()


def selectData():
    query = "select * from student"
    connection = createConnection()
    cursor = connection.cursor()
    cursor.execute(query)
    data = cursor.fetchall()
    for element in data:
        if element[1] == 'Radha':
            print(f"Student id : {element[0]}, Name : {element[1]}, Age : {element[2]}")




try:
    choice = int(input("Press 1: Create Table\nPress 2: Insert data\nPress 3: Select data "))
    if choice == 1:
        createTable()

    elif choice == 2:
        insertData()

    elif choice == 3:
        selectData()

    else:
        print("Invalid choice")

except Exception as e:
    print(f"{e}")