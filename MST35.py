import numpy as np
with open("student_records.txt","r") as f : 
		d = dict()
		data = f.readlines()
		for line in data : 
			cleaned_line = line.strip()
			arr = cleaned_line.split(',')
			d[arr[0]] = {
			"name" : arr[1],
			"m1" : int(arr[2]),
			"m2" : int(arr[3]),
			"m3" : int(arr[4])
			}
marks_list = []
for students in d : 
	marks_list.append([d[students]["m1"],d[students]["m2"],d[students]["m3"]])
marks = np.array(marks_list)
# print(marks)

sorted_marks = np.sort(marks,axis = 1)
avg_scores = (np.mean(sorted_marks[:,-2:],axis = 1)/20 )*100
print(avg_scores)
conditions = [
    avg_scores >= 90,
    avg_scores >= 80,
    avg_scores >= 70,
    avg_scores >= 60
]
choices = ['A', 'B', 'C', 'D']
grades = np.select(conditions, choices, default='F')

print(grades)

print(np.max(marks[:,1]))
print(np.min(marks[:,1]))

