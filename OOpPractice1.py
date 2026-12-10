class Student:
	def __init__(self,name):
		self.__name = name

	def get_name(self):
		print(self.__name)
		self.__name = "Akshat"
		print(self.__name)

s1 = Student("Aishwarya")
s1.get_name()