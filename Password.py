print("Heyy folks this is a password generator which generates 5 passwords satisfying you demands")
length = int(input("What should be the length of the password=> "))
upper = int(input("How many upper case letter you want=> "))
lower = int(input("How many lower case letter you want=> "))
special_char = int(input("How mnay special character you want=> "))
number = int(input("How many number you want=> "))
def password():
    import random
    import string
    final_upper = ''
    for i in range(upper):
        letter = random.choice(string.ascii_uppercase)
        final_upper+=letter
    final_lower = ''
    for i in range(lower):
        letter = random.choice(string.ascii_lowercase)
        final_lower+=letter
    number_final = ''
    for i in range(number):
        number_final += str(random.randint(0, 9))
    final_special = ''
    for i in range(special_char):
        spec = str(random.choice(string.punctuation))
        final_special+=spec
    for i in range(5):
        structured_password = final_lower+final_upper+final_special+number_final
        char_list = list(structured_password)
        random.shuffle(char_list)
        final_password = ''.join(char_list)
        print("The password of your demands can be this=> ",final_password)
if number + upper + lower + special_char == length:
    password()
else:
    print("Your demands does'nt match to the password length")