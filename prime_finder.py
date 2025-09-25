def prime_checker():
    n = int(input("Enter the number here=> "))
    if n<=1:
        print("Enter a valid value")
    else:
        for i in range(2,n):
            if n%i==0:
                print(f"{n} is not a prime number")
                break
        else:
            print(f"Yes {n} is a prime number")

def prime_in_range():
    a = int(input("From which number you want to begin(this number will be included)=> "))
    b = int(input("Till what number you are willing to go (this number will be included)=> "))
    list_of_prime = []
    for i in range(a, b + 1):
        if i > 1:
            for j in range(2, i):
                if i % j == 0:
                    break
            else:
                list_of_prime.append(i)
    if len(list_of_prime)==0:
        print("There are no prime numbers within this range")
    else:
        print(f"The prime number within the given range which was {a} to {b} in a list are\n",list_of_prime)
        print("The total number of prime numbers are ",len(list_of_prime))

def prime_finder():
    print("""
          Hey folks welcome to the Prime Hunter
          Here we have two operations
          If you want to check whether the number is prime or not press 1
          If want prime within a range the press 2""")
    choice = input("Enter the operation number here=> ").strip()
    if choice == "1":
        prime_checker()
    elif choice == "2":
        prime_in_range()
    else:
        print("Invalid input")
prime_finder()