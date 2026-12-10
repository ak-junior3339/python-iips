import numpy as np    
array = np.array([
	[5000,3000,4000],
	[3000,200,1000],
	[15000,2000,1400]
])
total = np.sum(array,axis=1)
print(total)
net_bills = np.where(total > 10000,(total - (total*0.1)),total)
print(net_bills)
condition = [
net_bills < 5000,
(net_bills >= 5000) & (net_bills < 20000),
net_bills >= 20000 
]
choice= ["LOW","MEDIUM","HIGH"]
categories = np.select(condition,choice,default='LOW')
print(categories)
