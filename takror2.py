n=int(input("n= "))
sonlar=[]
lamp=False

for i in range (n):
    son=int(input("son= "))
    sonlar.append(son)

for x in sonlar:
    if sonlar.count(x)>=2:
        lamp=True
        break
    
if lamp==False:
    print("sonlar takrorlanmagan")
else:
    print("sonlar takrorlangan")
