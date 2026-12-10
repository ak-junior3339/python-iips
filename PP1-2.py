def track_calls(function):
	count = 0 
	def wrapper(net_bill):
		nonlocal count
		count = count + 1
		print("Call Number :",count)
		print("Net Bill recieved : ",net_bill)
		category = function(net_bill)
		print("Category : ",category)
		return category
	return wrapper


@track_calls
def get_category(net_bill) :
	if net_bill < 5000:
		return "LOW"
	elif net_bill >=5000 and net_bill < 20000:
		return "MEDIUM" 
	elif net_bill >= 20000:
		return "HIGH"

get_category(3000)
get_category(15000)
get_category(30000)