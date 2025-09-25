def easy():
    import random
    a = random.randint(1, 10)
    for i in range(1,4):
        num = int(input("Enter any number you have 3 chances: "))
        if num==a:
            print("Spot on you made it")
            break
        else:
            print("OHH no you failed it , try again")
    print("The number was ",a)
def medium():
    import random
    a = random.randint(1, 25)    
    for i in range(1,6):
        num = int(input("Enter any number you have 3 chances: "))
        if num==a:
            print("Spot on you made it")
            break
        else:
            print("OHH no you failed it , try again")
    print("The number was ",a)
def hard():
    import random
    a = random.randint(1, 50)
    for i in range(1,11):
        num = int(input("Enter any number you have 3 chances: "))
        if num==a:
            print("Spot on you made it")
            break
        else:
            print("OHH no you failed it , try again")
    print("The number was ",a)
def num_guess():
    print("Choose the difficulty level\n1 for easy\n2 for medium\n3 for hard")
    choice = input("Enter here: ")
    if choice not in ["1","2","3"]:
        print("Invalid")
        return
    if choice=="1":
        easy()
    elif choice=="2":
        medium()
    elif choice=="3":
        hard()

num_guess()