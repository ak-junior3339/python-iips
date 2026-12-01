def log_discount(function):
	count = 0 
	def wrapper(price,discount):
		nonlocal count 
		count = count + 1
		print("Call number : ",count)
		print("Original Price : ",price)
		print("Discount : ",discount)
		result = function(price,discount)
		print("Final Price : ",result)
		return result
	return wrapper

@log_discount
def calculate_discount(price,discount):
	return price - (price * (discount/100))

calculate_discount(1000,10)
calculate_discount(2000,5)
calculate_discount(4000,50)