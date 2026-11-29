def pow(a,n):
	if n==1:
		return a 
	else :
		return a * pow(a,n-1)

n = pow(2,3)
print(n)