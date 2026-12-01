def decorator(function):
	def wrapper(*args):
		print("Parameters : ",*args)
		max = function(*args)
		print("maximum returned : ", max)
		return max
	return wrapper


@decorator
def maximum(a,b,c):
	if (a>b and a>c):
		return a
	elif (b > a and b > c):
		return b
	else :
		return c


maximum(1,2,3)