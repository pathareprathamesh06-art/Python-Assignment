Even=lambda No:(No % 2==0)

def main():
    Data=[]
    for i in range(1,11,1):
        Value=int(input("Enter the Elements :"))
        Data.append(Value)
        print("Given Data",Data)

    Filter=list(filter(Even,Data))
    print("Data After Filter:",Filter)

if __name__=="__main__":
    main()

