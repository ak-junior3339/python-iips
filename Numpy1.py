import numpy as np 
A = np.array([
	[40,25],
	[35,30],
	[50,20]
	])
B = np.array([
	[10],
	[20]
	])
C = A @ B
print(C)
print(C[:,0].sum())