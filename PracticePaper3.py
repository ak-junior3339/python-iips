def add_entry():
	try:
		member_id=str(input("Enter the Member ID : "))
		name=str(input("Enter the Name : "))
		book_id=str(input("Enter the Book ID : "))
		days_kept=int(input("Days Book Kept: "))
		
		with open ("library_log.txt",'a') as f : 
			f.write(member_id+','+name+','+book_id+','+str(days_kept)+'\n')

	except ValueError:
			print("Please Input a Whole Number...")
			add_entry()
def read_log():
	d = dict()
	file = open("rejected_records.txt",'a')
	with open("library_log.txt",'r') as f:
		data = f.readlines()
		for line in data : 
			arr = (line.strip()).split(',')
			if(len(arr)!=4):
				file.write(line+"\n")
				continue
			if not(line.strip()):
				return

			if arr[0] not in d.keys():
				d[arr[0]] = {
					"name" : arr[1],
					"BooksIssued-Kept" : [(arr[2],arr[3])], 
				}
			else:
				d[arr[0]]["BooksIssued-Kept"].append((arr[2],arr[3]))

	file.close()
	return d 


def  generate_fine_report () :
	data = read_log()
	d = dict()
	for key,value in data.items():
		status,fine = calculate_fine(key,value['BooksIssued-Kept'])
		d[key] = {
		"name" : value["name"],
		"books_issued" : len(value["BooksIssued-Kept"]),
		"total_fine" : fine,
		"status" : status
		}
	return d

def calculate_fine(memberID,data):
	penalty_days = 0
	if(memberID[0] == 'S') : 
		for i in data:
			if int(i[1]) > 14 : 
				penalty_days = int(i[1]) - 14
	elif(memberID[0] == 'F') : 
		for i in data:
			if int(i[1]) > 30 : 
				penalty_days = int(i[1]) - 30

	if penalty_days > 7 : 
		overdue_penalty_days = penalty_days - 7
		penalty_days = penalty_days - overdue_penalty_days

	if (penalty_days < 7):
		fine = penalty_days * 2
	else : 
		fine = penalty_days * 2
		fine += overdue_penalty_days * 5

	if (fine > 500):
		fine = 500

	status = generrate_status(fine)

	return status,fine

def generrate_status(fine):
	status = ''
	if (fine == 0):
		status = 'CLEAR'
	elif (fine <=100 and fine > 0):
		status = 'WARNING'
	else:
		status = 'BLOCKED'

	return status

# add_entry()
# print(read_log())
print(generate_fine_report())


