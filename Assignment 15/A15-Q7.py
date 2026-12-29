String=lambda S:len(S)>=5

def main():
    Data=[] 
    for i in range(1,4,1):
        Value=str(input("Enter the Name:"))
        Data.append(Value)
        print("Your Given Name:",Data)

    Ans=list(filter(String,Data))
    if Ans:
            print("The String having length greater than 5:",Ans)
    else:
            print("The String Dosnt have length greater than 5")

if __name__=="__main__":
    main()