def fun():
    x=10
    print(x)   #code will run till here because this x is local variable of fun()
fun()
print(x)       #x is not define global therefore name error


#Therefore code will show name error no O/P till line 3