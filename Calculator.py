def addition(x,y):
    return x+y
def subtraction(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def division(x,y):
    if y==0:
        return "Mathematical error"
    return x/y
def calculator():
    print("Select operation\n1-sum\n2-subtract\n3-multiply\n4-division")
    choice = input("Enter your operatio 1/2/3/4 = ")

    if choice not in ['1','2','3','4']:
        print("Invalid operation")
        return
    a = float(input("Enter the first number ").strip())
    b = float(input("Enter the second number ").strip())

    if choice == '1':
        print("Result:",addition(a,b))
    elif choice == '2':
        print("Result:",subtraction(a,b))
    elif choice == '3':
        print("Result:",multiplication(a,b))
    elif choice == '4':
        print("Result:",division(a,b))

calculator()