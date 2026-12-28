def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    multiplication = lambda a, b: a * b

    print("Multiplication is:", multiplication(num1, num2))


if __name__ == "__main__":
    main()