Divide=lambda A:A%3==0 and A%5==0 

def main():
    Data=[]
    for i in range(6):
        Value=int(input("Enter the elements:"))
        Data.append(Value)
        print("Your Given Data",Data)

    Filter=list(filter(Divide,Data))
    if Filter:
        print("Your Filter Data is:",Filter)
    else:
        print("----There is No Number Divisiable By 3&5----")

if __name__=="__main__":
    main()