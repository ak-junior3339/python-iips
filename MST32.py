def log_computation(function):
	count = 0
	def wrapper(final_marks):
		nonlocal count
		count = count + 1
		print("Call Number : ",count)
		print("Input : ",final_marks)
		grade = function(final_marks)
		print("Computed Grade : ",grade)
		return grade
	return wrapper

@log_computation
def compute_grade(final_marks): 
	if final_marks >= 80:
		return 'A'
	elif final_marks < 80 and final_marks >= 60 :
		return'B'
	elif final_marks < 60 and final_marks >= 40 :
		return'C'
	else :
		return 'F'

compute_grade(75)
compute_grade(85)
compute_grade(43)
