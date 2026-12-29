Greater=lambda A,B,C: A if(B<=A and C<=A) else (B if C<=B else C)
    

    

def main():
    A=int(input("Enter the number:"))
    B=int(input("Enter the number:"))
    C=int(input("Enter the number:"))

    Ans=Greater(A,B,C)
    print(Ans,"is Greater")
    
if __name__=="__main__":
    main()