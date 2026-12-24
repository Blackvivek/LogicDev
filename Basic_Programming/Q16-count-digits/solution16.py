digits = int(input("enter a number: "))
count = 0
while digits > 0:
    count = count +1
    digits = digits//10
print ("number of digits: ",count)