def sps():
    import random
    H_s = 0    
    C_s = 0
    print("""    
          Hey folks !! welcome to the Stone-paper-scissor game
          Here you will play this game with computer    
          You will be having 5 games    
          Choose your option     
          for Stone enter 1    
          for Paper enter 2    
          for Scissor enter 3 """)
    for i in range(5):
        Human_choice = int(input())    
        Computer_choice = random.choice([1,2,3])    
        if Human_choice==1 and Computer_choice==1:    
            print("Hey you both chose the Same\nIt's a draw") 
            H_s+=1
            C_s+=1
        elif Human_choice==1 and Computer_choice==2:
            print("Hey computer chose Paper\nYou lost")
            C_s+=1
        elif Human_choice==1 and Computer_choice==3:
            print("Hey computer chose Scissor\nYou won")
            H_s+=1
        elif Human_choice==2 and Computer_choice==1:
            print("Hey computer chose Stone\nYou won")
            H_s+=1
        elif Human_choice==2 and Computer_choice==2:
            print("Hey you both chose the Same\nIt's a draw")
            H_s+=1
            C_s+=1
        elif Human_choice==2 and Computer_choice==3:
            print("Hey you computer chose Scissor\nYou Lost")
            C_s+=1
        elif Human_choice==3 and Computer_choice==1:
            print("Hey computer chose Stone\nYou won")
            H_s+=1
        elif Human_choice==3 and Computer_choice==2:
            print("Hey computer chose Paper\nYou Lost")
            C_s+=1
        elif Human_choice==3 and Computer_choice==3:
            print("Hey you both chose the Same\nIt's a draw")
            C_s+=1
            H_s+=1
        else:
            print("Invalid input")
    print("That was a wonderful game")
    if H_s>C_s:
        print(f"Letssss gooo you won you score is {H_s} and the computer's score is {C_s}")
    elif C_s>H_s:
        print(f"OOOOO Tough luck you lost you score is {H_s} and the computer's score is {C_s}")
    elif C_s==H_s:
        print(f"Ohhh goshh neck to neck you both won {H_s} matches")

print("Hey welcome to stone paper scissor game")
sps()