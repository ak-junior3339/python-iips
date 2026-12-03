net_bill = lambda x,y,z : round((x+y+z) - float((x+y+z) * 0.1),2) if (x + y + z) > 10000 else round((x+y+z),2)
print(net_bill(5000,5000,10000))
print(net_bill(5000,2000,1000))