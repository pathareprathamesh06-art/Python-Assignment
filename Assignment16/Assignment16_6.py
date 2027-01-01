def Check(No):
     if No>=1:
        print(f"The Given Number is Positive Number:{No}")
     elif No==0:
        print("The Given Number is Zero")
     else:
        print(f"The Given Number is Negative Number:{No}")
        
def main():
    try:
        Value=int(input("Enter The Number:"))
       
    except ValueError:
        print(f"Please Enter Valid Integer")
        return   
    
    Ans=Check(Value)

if __name__=="__main__":
    main()



