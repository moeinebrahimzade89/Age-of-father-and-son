def AgeChack(Age):
    if  Age > 140 or Age < -1 :
        while 1:
            print("The age is wrong")
            Age = int(input("Re-enter the Age's life:")); quit() if Age == -1 else None
            if  Age < 140 and Age >= -1 : break
    return Age

while True:       
    try:
        Father = int(input("Father's age:")); quit() if Father == -1 else None
        Father = AgeChack(Father)
        break
    except ValueError:
        print("The entered age is not a number.")
while True:
    try:
        Son = int(input("Son age:")); quit() if Son == -1 else None
        Son = AgeChack(Son)
        break
    except ValueError:
        print("The entered age is not a number.")
print("Age difference:{}".format(Father - Son))
        
    
