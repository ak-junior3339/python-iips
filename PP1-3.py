class Patient:
	def __init__(self,patient_id,name,charges):
		self.patient_id = patient_id
		self.name = name
		self.__charges = charges
	def get_charges(self):
		return self.__charges
	def set_charges(self,index,amount):
		if amount < 0 or not(0<=index<=2):
			print("Illegeal Input Sent.Please Recheck")
			return 
		else :
			self.__charges[index] = amount
	def display(self):
		print(self.patient_id,self.name,self.get_charges())

p1 = Patient("101","Aishwarya",[5000,2000,4500])
p1.display()
p1.set_charges(1,4000)
p1.display()
p1.set_charges(6,4000)



