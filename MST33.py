class Student:
	def __init__(self,roll,name,marks):
		self.roll_no = roll
		self.name = name
		self.__marks = marks
	def get_marks(self):
		return self.__marks
	def display(self):
		print("Roll Number : ",self.roll_no)
		print("Name : ",self.name)
		print("Marks : ",self.get_marks())
s1 = Student("08","Aishwarya",[15,17,18])
s1.display()