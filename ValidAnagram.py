def anagram_checker(str1,lst):
	for ch in str1.lower():
		if ch in lst and len(lst)!=0:
			lst.remove(ch)
			print(lst)
		else:
			print("Not a Valid Anagram")
			return 

	if(len(lst) == 0):
		print("Valid Anagram")
	else:
		print("Not a Valid Anagram")

str1 = str(input("Enter the String 1 : "))
str2 = str(input("Enter the String 2 : "))
anagram_checker(str1,list(str2.lower()))