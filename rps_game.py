import random

op = ["rock", "paper", "scissor"]
us = 0
cs = 0
round = 0
while True:
    cc = random.choice(op)
    uc = input("you can choice one of them rock, paper, scissor :- ")
    round += 1

    if uc == cc :
        print("tie")
    elif (uc == "rock" and cc == "scissor") or (uc == "scissor" and cc == "paper") or (uc == "paper" and cc == "rock"):
        print("you got a point")
        us += 1 
        print(f"your score {us}, bot score {cs}")
    elif(cc == "rock" and uc == "scissor") or (cc == "scissor" and uc == "paper") or (cc == "paper" and uc == "rock"):
        print(f"bot got a point ({cc})")
        cs += 1
        print(f"your score {us}, bot score {cs}")
    
    if round == 10:
        print(f"final : your score {us}, bot score {cs}")
        if us > cs:
            print("you won")
        elif us == cs:
            print("match tie")
        else:
            print("you lose")
        break



