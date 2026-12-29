Square=lambda No:(No**2)

def main():
    Data=[1,2,3,4,5,6]
    print("Input Data :",Data)

    MData =list(map(Square,Data))  
   
    print("Data Ater Map",MData)
if __name__=="__main__":
    main()