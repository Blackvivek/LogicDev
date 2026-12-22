a =(int(input("enter first number: ")))
b =(int(input("enter second number: ")))
c =(int(input("enter third number: ")))
if a>=b:
    if a>=c:
        print("maximum number is a = ", a)
    else:
        print("max number is c = ",c)
else:
    if b>=c:
        print("max number is ",b)
    else:
        print("max number is ",c)        