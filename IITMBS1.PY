name = input()
if (name == "odd_num_check"):
    n = int(input())
    if n%2!=0:
        print('yes')
    else:
        print('no')

elif name == "perfect_square_check":
    n = int(input())
    for i in range(1, n + 1):
        if i * i == n:
            print('yes')
            break
        elif i * i > n:
            print('no')
            break
        
elif name == "vowel_check":
    n = input()
    vowels = "aeiouAEIOU"
    for ch in n:
        if ch in vowels:
            print("yes")
            break
    else:
        print("no")
        
elif(name=="divisibility_check"):
    n = int(input())
    if (n%2==0 and n%3==0):
        print("divisible by 2 and 3")    
    elif n%2==0:
        print('divisible by 2')
    elif (n%3==0):
        print('divisible by 3')

    else:
        print("not divisible by 2 and 3")

elif(name == "palindrominator"):
    n = str(input())
    reverse = ''
    if len(n)>1:
        for i in range(0,len(n)-1):
            reverse= n[i] + reverse
        print(n+reverse)
    else:
        print(n)

elif(name=="simple_interest"):
    principal_amount = int(input())
    n_years = int(input())
    if 0 < n_years < 10 :
        si = (principal_amount * 5 * n_years)/100
    elif n_years >= 10 :
        si = (principal_amount * 8 * n_years)/100
    final_si = round(si)
    print(final_si)
else:
    print("Invalid Operation")