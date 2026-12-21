unlilar = set("aeiou")
gap = input("Gap: ").lower()

bor = set(gap) & unlilar
yoq = unlilar - bor

print("Ishlatilganlar:",(bor))
print("Ishlatilmagan:", sorted(yoq))