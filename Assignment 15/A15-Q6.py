from functools import reduce

Smaller=lambda A,B:A if A<=B else B

def main():
    Data=[]
    for i in range(1,11,1):
        Value=int(input("Enter The Number :"))
        Data.append(Value)
        print("Your Data",Data)

    Reduce=reduce(Smaller,Data)
    print("Your Reduce Data :",Reduce)

if __name__=="__main__":
    main()