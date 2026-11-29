def add_item():
	try:
		with open("inventory.txt","a+") as f:
			f.seek(0)
			item_code=str(input("Enter the Item Code : "))
			item_name=str(input("Enter the Item Name : "))
			category=str(input("Enter the Category : "))
			unit_price=int(input("Enter the Unit Price : "))
			stock=int(input("Enter the Stock : "))
			reorder_level=int(input("Enter the reorder_level : "))
			if(unit_price < 0 or stock < 0 or reorder_level <0) :
				print("Negetive Price Entered!")
				return
			data = f.readlines()
			for line in data:
				if (line.strip().split(','))[0] == item_code:
					print("Duplicate Item Code detected!")
					return 
			f.write(item_code+","+item_name+","+category+","+str(unit_price)+","+str(stock)+','+str(reorder_level)+"\n")
	except ValueError:
		print("Enter a Whole Number Please...")

def read_inventory():
	d = dict()
	with open ("inventory.txt","r") as f:
		data = f.readlines()
		for line in data:
			arr = line.strip().split(',')
			d[arr[0]] = {
			"item_name" : arr[1],
			"category":arr[2],
			"unit_price":arr[3],
			"stock":arr[4],
			"reorder_level":arr[5]
			}
	return d

# P101,Pencil,Stationary,5,50,20
def generate_stock_report():
	d = dict()
	with open ("inventory.txt","r") as f:
		data = f.readlines()
		for line in data : 
			arr = (line.strip()).split(',')
			if(arr[2] in d.keys()):
				d[arr[2]].append(arr)
			else:
				d[arr[2]] = [arr]
	with open("stock_report.txt","w") as f:
		for categories in sorted(d.keys()):
			f.write("Category : "+categories+"\n")
			for arr in d[categories]:
				stock_value = int(arr[3]) * int(arr[4])
				stock_status = find_status(int(arr[4]),int(arr[5]))
				f.write(
                    arr[0] + "," +
                    arr[1] + "," +
                    str(stock_value) + "," +
                    stock_status + "\n"
                )
			total = category_total(d[categories])
			f.write("category total: "+str(total)+"\n")
def find_status(stock,reorder_val):
	stock_status = ''
	if(stock == 0):
		stock_status = "OUT"
	elif (stock > 0 and stock <= reorder_val):
		stock_status = "REORDER"
	elif(stock > (reorder_val*4)):
		stock_status="OVERSTOCK"
	else:
		stock_status="OK"

	return stock_status

def category_total(items):
    if len(items) == 0:
        return 0

    stock_value = int(items[0][3]) * int(items[0][4])

    return stock_value + category_total(items[1:])


def menu(count):
	print("\n----- WAREHOUSE STOCK MANAGEMENT -----")
    print("1. Add Item")
    print("2. Update Stock")
    print("3. Generate Report")
    print("4. Exit")

    choice = input("Enter your choice: ")
    if choice == 1 : 
    	add_item()
    	menu(count + 1)
	elif choice == 2 :
		item_code = str(input("Enter the Code :"))
		quantity = int(input("Enter the Quantity : "))
		d = read_inventory()
		if item_code not in d.keys():
			print("Invalid Item Code")
			menu(count+1)
		if (quantity < 0 and (d[item_code]["stock"] + quantity) < 0):
			print("Oversale")
			menu(count + 1)
		else : 
			d[item_code]["stock"] = d[item_code]["stock"] + quantity

		with open("inventory.txt","w") as f:
			for key,value in d.items():
				f.write(key+","+value["item_name"]+","+value["category"]+","+value["unit_price"]+","+value["stock"]+','+value["reorder_level"]+"\n")
	elif choice == 3 :
		generate_stock_report()
		menu(count+1)
	elif choice == 4:
		return count 
	else:
		print("invalid choice")

print(read_inventory())





