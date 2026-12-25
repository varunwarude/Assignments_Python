num = int(input("Enter a number: "))

binary = 0
digit = 1

while num > 0:
    remainder = num % 2
    binary = binary + remainder * digit
    digit = digit * 10
    num = num // 2

print(binary)