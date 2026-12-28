from functools import reduce

def main():
    Data = [1,2,3,4,5]

    print("Input data : ", Data)

    RData = reduce(lambda A, B: A + B, Data)
    print("Addition of all elements : ", RData)


if __name__ == "__main__":
    main()