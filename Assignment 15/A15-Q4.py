from functools import reduce

Add=lambda A,B:A+B

def main():
    Data=[]
    for i in range(1,7,1):
        Value=int(input("Enter The Elements :"))
        Data.append(Value)
        print("Your Given Data",Data)

    Reduce=(reduce(Add,Data))
    print("Your List After reduce:",Reduce)

if __name__=="__main__":
    main()