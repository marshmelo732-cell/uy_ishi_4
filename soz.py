a=set(input("1-gap: ").lower().split())
b=set(input("2-matn: ").lower().split())

print("Umumiy sozlar",a&b)
print("Ikkalasida ham yoq sozlar",a^b)
print("Barcha sozlar",a|b)