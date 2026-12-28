from functools import reduce

def main():
    Data = [10,25,5,40,15]

    print("Input data : ", Data)

    RData = reduce(lambda A, B: A if A < B else B, Data)
    print("Minimum element : ", RData)


if __name__ == "__main__":
    main()