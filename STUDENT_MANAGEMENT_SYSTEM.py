import mysql.connector 

conn = mysql.connector.connect(
    host = 'localhost',
    port = 3306,
    user = "root",
    password = "khushi",
    database = "PDBC"
)

cursor = conn.cursor()
print("I am khushi ")
while True:
	print('''
===== STUDENT MANAGEMENT SYSTEM =====
1. Add Student
2. Display All Students
3. Search Student by Name
4. Update Student Fees
5. Delete Student
6. Exit
''')
	n = int(input("Enter your choice: "))
	match n:
		case 1:
			id = int(input("Enter Student ID: "))
			name = input("Enter Student Name: ")
			course = input("Enter Course: ")
			fees = int(input("Enter Fees: "))
			city = input("Enter City: ")
			query = "insert into student(sid,sname,course,fees,city) values(%s,%s,%s,%s,%s)"
			cursor.execute(query,(id,name,course,fees,city))
			conn.commit()
			print("\nStudent inserted successfully.\n")
		case 2:
			query = "Select * from student"
			print("(ID,Name,Course,Fees,City)")
			cursor.execute(query)
			for row in cursor:
				print(row)
			print()
		case 3:
			str = input("Enter name to search: ")
			query = "Select * from student where sname like %s"
			cursor.execute(query,("%"+str+"%",))
			print("(ID,Name,Course,Fees,City)")
			for row in cursor:
				print(row)
			print()
		case 4:
			id = int(input("Enter Student ID: "))
			nfess = int(input("Enter New Fees: "))
			query = "update student set fees = %s where sid = %s"
			cursor.execute(query,(nfess,id))
			conn.commit()
			print("\nStudent fees updated successfully.\n")
		case 5:
			id = int(input("Enter Student ID: "))
			query = "Delete from student where sid = %s"
			cursor.execute(query,(id,))
			conn.commit()
			print("\nStudent deleted successfully.\n")
		case 6:
			print("\nThank you for using Student Management System.\n")
			conn.close()
			break
		case __:
			print("Try Again")
			



