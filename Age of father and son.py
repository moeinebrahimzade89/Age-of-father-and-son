def AgeChack(Age):
    if  Age > 140 or Age < -1 :
        while 1:
            print("The age is wrong")
            Age = int(input("Re-enter the Age's life:")); quit() if Age == -1 else None
            if  Age < 140 and Age >= -1 : break
    return Age

def  is_int(Age):
    try:
        Age = int(Age)
        return Age
            
    except ValueError:
        while True:
            print("The entered age is not a number.")
            Age =(input("Re-enter the Age's life:"))
            try:
                Age = int(Age)
                return Age
            except ValueError:
                continue
    
Father = (input("Father's age:"))
Father = is_int(Father)
Father = AgeChack(Father)
  
Son = (input("Son's age:"))
Son = is_int(Son)
Son = AgeChack(Son)  
    
print(f"The difference between the father and son is {Father - Son} years.")
        
    
