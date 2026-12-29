from functools import reduce

Product=lambda A,B:A*B

def main():
    Data=[]
    for i in range(6):
        Value=int(input("Enter The Number:"))
        Data.append(Value)
        print("Your Data :",Data)

    Ans=reduce(Product,Data)
    print("Your reduce Data:",Ans)

if __name__=="__main__":
    main()

