def log_compute(function):
	count = 0
	def wrapper(*args):
		nonlocal count
		count = count + 1
		print("Call Number : ",count)
		print("Parameters : ",*args)
		grade = function(*args)
		print("Final grade : ",grade)
		return grade 
	return wrapper






@log_compute
def compute_grade(final_perc):
	if final_perc >= 80:
		return 'A'
	elif final_perc < 80 and final_perc >= 60 :
		return'B'
	elif final_perc < 60 and final_perc >= 40 :
		return'C'
	else :
		return 'F'




print(compute_grade(85))
print(compute_grade(72))
print(compute_grade(45))
