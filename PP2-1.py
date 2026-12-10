visit_points = lambda a,b,c : (((a+b+c)-min(a,b,c)) * 2)+10 if(a >12 and b >12 and c >12) else (((a+b+c)-min(a,b,c)) * 2)
print(visit_points(20,25,14))