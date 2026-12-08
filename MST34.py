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

class Result(Student):
	def __init__(self,roll,name,marks):
		super().__init__(roll,name,marks)
		self.best_marks = 0
		self.grade = ''

	def final_marks(self):
		marks = self.get_marks()
		best_two_avg = lambda a,b,c : round(float(((a+b+c) - min(a,b,c))/2),2)
		self.best_marks = round(((best_two_avg(marks[0],marks[1],marks[2]))/20),2)*100
		if final_marks >= 80:
			self.grade =  'A'
		elif final_marks < 80 and final_marks >= 60 :
			self.grade = 'B'
		elif final_marks < 60 and final_marks >= 40 :
			self.grade = 'C'
		else :
			self.grade =  'F'

	def display():
		print("Roll Number : ",self.roll_no)
		print("Name : ",self.name)
		print("Marks : ",self.final_marks)
		print("Grade : ",self.grade)





