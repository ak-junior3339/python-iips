class Parent:
	def __init__(self,name):
		self.name = name

class Child (Parent):
	def __init__(self,name,surname):
		self.surname = surname
		super().__init__(name)
	def show(self):
		print(self.name)
		print(self.surname)

c = Child("Aishwarya","Singh")
c.show()