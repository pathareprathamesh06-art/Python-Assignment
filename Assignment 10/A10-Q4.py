def Even(Data):
    for i in range(1, Data + 1):
        if i % 2 == 0:
            print(i)

def main():
    Value1 = int(input("Enter the number: "))
    Even(Value1)

if __name__ == "__main__":
    main()
