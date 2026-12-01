best_two_avg = lambda a,b,c : round(float(((a+b+c) - min(a,b,c))/2),2)

print(best_two_avg(12,17,15))