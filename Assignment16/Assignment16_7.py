#Boolen=lambda No:No%5==0
def Boolean(No):
    Result=No%5==0
    return Result           #return No%5==0  

def main():
    try:
       Value=int(input("Enter The Number:"))
    except ValueError:
        print("Please Enter the Vaild Integer")
        return
    
    Ans=Boolean(Value)
    print(Ans)

if __name__=="__main__":
    main()