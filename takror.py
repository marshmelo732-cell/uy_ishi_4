n=int(input("n= "))
son=[]
son2=[]
son3=[]
for i in range (n):
        son1=int(input("son= "))
        son.append(son1)
        if son.count(son1)==2:
                son2.append(son1)
for x in  son:
        if son.count(x) ==1:
                son3.append(x)
                


print(son)
print(set(son))
print("Takrorlangan sonlar: ",son2)
print("Bir marta uchragan sonlar: ",son3)






