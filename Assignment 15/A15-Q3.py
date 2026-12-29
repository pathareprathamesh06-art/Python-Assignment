Odd=lambda No:(No%3==0)

def main():
    Data=[]
    for i in range(1,11,1):
        Value=int(input("Enter the Elements:"))
        Data.append(Value)
        print("Your Given Data:",Data)

    Filter=list(filter(Odd,Data))   
    print("Your Filter Data is:",Filter)
if __name__=="__main__":
    main()