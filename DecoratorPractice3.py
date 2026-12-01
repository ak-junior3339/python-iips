def decorator(function):
	def wrapper(n):
		if (n > 0):
			print("Positivity Verfied!")
			square = function(n)
			print("Square = ",square)
			return square
		else : 
			print("Please Give a Positive number")
	return wrapper

@decorator
def square(n):
	return (n*n)


square(10)
square(-10)