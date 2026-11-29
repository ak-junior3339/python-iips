def add_employee():
	emp_code = str(input("Enter the Employee Code : "))
	name = str(input("Enter the Name : "))
	daily_wage = int(input("Enter the daily wage : "))
	w1 = int(input("Enter the Attedence in Week 1 :"))
	w2 = int(input("Enter the Attedence in Week 2 :"))
	w3 = int(input("Enter the Attedence in Week 3 :"))
	w4 = int(input("Enter the Attedence in Week 4 :"))

	if max(w1,w2,w3,w4) > 6:
		print("Illegeal Weekely attendence entered")
		return 

	with open ("employee_records.txt",'a+') as f : 
		f.seek(0)
		data = f.readlines()
		for line in data : 
			if ((line.strip()).split(','))[0] == emp_code : 
				print("Duplicate Employee Code Detected!  Terminating....")
				return
		f.write(emp_code+","+name+","+str(daily_wage)+","+str(w1)+","+str(w2)+','+str(w3)+','+str(w4)+"\n")


def read_employee():
	d = dict()
	with open ("employee_records.txt",'r') as f : 
		data = f.readlines()
		for line in data:
			if not line.strip():
				continue
			arr = (line.strip()).split(',')
			d[arr[0]] = {
				"name" : arr[1],
				"daily_wage" : arr[2],
				"week1" : arr[3],
				"week2" : arr[4],
				"week3" : arr[5],
				"week4" : arr[6],
			}

	return d 


# gross pay = total days in month x daily wage 
# every perfect week = +150 under bonus
# taxation policy 
# net pay = gross + bonus - tax

def generate_payroll():
	with open ("employee_records.txt",'r') as f:
		data = f.readlines()
		file = open ("payroll_report.txt",'w')
		count = 0
		for line in data:
			if not line.strip():
				continue
			arr = (line.strip()).split(',')
			gross_pay,bonus,tax,net_pay = calculate_pay(int(arr[2]),int(arr[3]),int(arr[4]),int(arr[5]),int(arr[6]))
			file.write(arr[0]+","+arr[1]+","+str(gross_pay)+","+str(bonus)+","+str(tax)+','+str(net_pay)+"\n")
			count+=1
		file.write("Count = "+str(count)+"\n")



def calculate_pay(wage,w1,w2,w3,w4):
	gross_pay = (w1+w2+w3+w4) * wage
	perfect_week = 0 
	for i in [w1,w2,w3,w4] :
		if (i == 6) : 
			perfect_week +=1

	bonus = perfect_week * 150

	tax = 0 
	if gross_pay>= 10000 and gross_pay<15000 : 
		tax = 200
	elif gross_pay>=15000:
		tax = 400

	net_pay = (gross_pay + bonus) - tax 

	return gross_pay,bonus,tax,net_pay

generate_payroll()
		