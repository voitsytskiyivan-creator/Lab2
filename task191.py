print ("введіть розміри цегли (a,b,c)")
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
print ("введіть розміри отвору (d,e)")
d = int(input("d: "))  
e = int(input("e: "))
if (a <= d and b <= e) or (a <= e and b <= d) or (a <= d and c <= e) or (a <= e and c <= d) or (b <= d and c <= e) or (b <= e and c <= d):
    print ("Чи зможе в'язень викидати цеглини? - Так")
else:
    print ("Чи зможе в'язень викидати цеглини? - Ні")