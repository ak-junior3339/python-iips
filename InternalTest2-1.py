def add_student():
	roll = str(input("Roll Number of the Student :"))
	name = str(input("Name of the Student : "))
	m1 = int(input("Enter Marks-1"))
	m2 = int(input("Enter Marks-2"))
	m3 = int(input("Enter Marks-3"))
	with open ("student_records.txt","a") as f : 
		f.write(roll+","+name+","+str(m1)+","+str(m2)+","+str(m3)+"\n")


def read_students():
	with open("student_records.txt","r") as f : 
		d = dict()
		data = f.readlines()
		for line in data : 
			cleaned_line = line.strip()
			arr = cleaned_line.split(',')
			d[arr[0]] = arr[1]+","+arr[2]+","+arr[3]+","+arr[4]

		return d


def generate_result():
	with open("student_records.txt","r") as f : 
		data = f.readlines()
		file = open("student_results.txt",'a')
		for line in data : 
			cleaned_line = line.strip()
			arr = cleaned_line.split(',')
			grade,final = calculate_grade(int(arr[2]),int(arr[3]),int(arr[3]))
			file.write(arr[0]+","+arr[1]+","+str(final)+","+grade+"\n")

		file.close()


def calculate_grade(m1,m2,m3):
	summ = (m1+m2+m3) - min(m1,m2,m3)
	final_perc = round(((summ / 2)/20),2)  * 100
	if final_perc >= 80:
		return 'A',round((summ / 2),2)
	elif final_perc < 80 and final_perc >= 60 :
		return'B',round((summ / 2),2)
	elif final_perc < 60 and final_perc >= 40 :
		return'C',round((summ / 2),2)
	else :
		return 'F',round((summ / 2),2)

def menu():
	print("1 - Add Student \n 2- View Record \n 3- Generate Result \n 4- Quit")
	op = int(input("Enter your option : "))
	if (op == 1):
		add_student()
		menu()
	elif(op == 2):
		read_students()
		menu()
	elif(op==3):
		generate_result()
		menu()
	elif(op==4):
		return 
	else:
		print("Enter valid Option")
		menu()
menu()

