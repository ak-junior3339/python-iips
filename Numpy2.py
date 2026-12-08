import numpy as np  
A = np.array([
	[10,5,2],
	[4,8,6]
	])
B = np.array([
	[10,2],
	[50,15],
	[300,80]
	])

C = A@B
print(C)