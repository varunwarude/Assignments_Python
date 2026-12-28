def main():
    Data = ["Python","Java","Machine","C","Programming"]

    print("Input data : ", Data)

    FData = list(filter(lambda Name: len(Name) > 5, Data))
    print("Data after filter : ", FData)


if __name__ == "__main__":
    main()