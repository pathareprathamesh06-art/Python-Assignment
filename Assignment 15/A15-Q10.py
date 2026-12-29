Even=lambda No:(No%2==0)

def main():
    Data=[]
    for i in range(7):
        Value=int(input("Enter the Elements:"))
        Data.append(Value)
        print("Your Data:",Data)

    Ans=list(filter(Even,Data))
    if Ans:
        print("Your Reduce Data:",Ans)
        print("The Count of Even Number is:",len(Ans))
    else:
        print("There is no even Elements In list:")

if __name__=="__main__":
    main()