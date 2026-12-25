num = 6

i = 1

total = 0

while (i < num):
    if (num % i ==0):
        total = total + 1

    i = i + 1

if (total == num) and (num > 0):
    print("it is perfect number")
else:
    print("it is not perfect number")



