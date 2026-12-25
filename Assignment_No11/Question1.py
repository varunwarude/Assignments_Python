num = 11

i = 2

is_prime = True

while(i < num):
    if (num % i == 0):
        is_prime = False
        break 
    i = i + 1

        
if (is_prime) and (num > 1):
    print("number is prime")
else:
    print("it is not prime ")
