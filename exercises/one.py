b1 = True
b2 = False
n = None
print(type(b1))
print(type(1.5))
a = float(input())
b = float(input())
c = a / b**2
print(c)
if c <= 18.5:
    print("1")
elif 18.5 < c <= 25:
    print("2")
elif 25 < c <= 30:
    print("3")
else:
    print("4")
