string = "Aishwarya"
def reverse(st,n):
	if n==0:
		return st[0]
	else:
		return st[n] + reverse(st,n-1)

print(reverse(string,len(string)-1))

