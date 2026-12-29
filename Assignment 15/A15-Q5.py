from functools import reduce

Greater=lambda A,B: A if A>=B else B

def main():
    Data=[]
    for i in range(1,7,1):
        Value=int(input("Enter the Elements:"))
        Data.append(Value)
        print("Your Data",Data)
    Reduce=reduce(Greater,Data)
    print("Your Reduce Data:",Reduce)
if __name__=="__main__":
    main()