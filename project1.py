def Store():
    print ("you desiced to go to the store to get a snack")
    print ("you knew this store like the back of your hand")
    snack = input("you had 2 dollars for a snack want to get chips, cookie or ice cream. ")
    if snack == "chips":
        print ("Yep you love chips they really hit the spot")
    elif snack == "cookie":
        print ("you can never go wrong with a cruchy cookie but you dont usally get them from the gas station")
    elif snack == "ice cream":
        print ("you just love icecream")
    else: 
        print ("alright funny guy")
    print (f"you got your {snack} now to pay")
    print ("you went to the register but you didnt know the man behind the contour")
    question = input ("Hey kid. have you herd the rummor going arond? ")
    if question == "no":
        print ("aparently people have been seeing this creature following them intill the talk to it then it goes away")
        print ("but it remebers what you says and visits you again when your older. its said that if you treat it bad it eats you")
        print ('but hey you didnt hear that from me kid')
    elif question == "yes":
        print ("oh ok alright.")
    print ("anyways that will be two dollars kid")
    print ("stay safe getting home")
    return

def Home():
    print (f"not done do the other one {name}")
    return

print ("                                            ")
print ("note please use yes or no for all questions")
print ("                                            ")
name = input("To get full imersion please enter your name. ") 
print (f"{name} {name} come on its time for school")
print ("i hate school nothing good ever happenes there")
print ("but its better then being in this house")
print (f"{name} took you long enough, also i wont be able to pick you up so you have to walk home.")
print ("fine")
print ("you spent the day going between classes and sitting by yourself")
print ("it got to the end of the day and you started to walk home but you wanted a snack")
print ("you knew if you got a snack it would be dark when you got home")
answer = input("do you want to get a snack? ") 
if answer == "yes":
    Store() 
elif answer == "no":
    Home()
else: 
    print ("error you died i siad yes or no")