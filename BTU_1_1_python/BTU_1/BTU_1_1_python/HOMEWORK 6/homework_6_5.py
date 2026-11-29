# შეიყვანეთ სამი სტრიქონი რომელიც წარმოადგენს სხვადასხვა ხილის დასახელებას (მაგ.
# Banana, Watermelon, Apple). დაბეჭდეთ ისინი ალფაბეტის ზრდადობის მიხედვით.
aa=input("Enter first fruit here: ")
bb=input("Enter second fruit here: ")
cc=input("Enter third fruit here: ")
a=aa.upper()
b=bb.upper()
c=cc.upper()
if a <= b and b <= c:
    print(a, b, c)
elif a <= c and c <= b:
    print(a, c, b)

elif b <= a and a <= c:
    print(b, a, c)
elif b <= c and c <= a:
    print(b, c, a)

elif c <= a and a <= b:
    print(c, a, b)
else:
    print(c, b, a)