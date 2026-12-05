rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
import random
a = int(input("What do you choose? Type 0 for Rock,1 for Paper or 2 for Scissors:"))
if a == 0:
    print(rock)
elif a == 1:
    print(paper)
elif a == 2:
    print(scissors)
else:
    print("Invalid choice")
choose =["rock","paper","scissors"]
b = random.choice(choose)
if b=="rock":
    c = 0
    print("Computer chose:")
    print(rock)
elif b=="paper":
    c = 1
    print("Computer chose:")
    print(paper)
else:
    c = 2
    print("Computer chose:")
    print(scissors)
if a==0 and c==1:
    print("Computer wins")
elif a==0 and c==2:
    print("You wins")
elif a==1 and c==0:
    print("You wins")
elif a==1 and c==2:
    print("Computer wins")
elif a==2 and c==0:
    print("Computer wins")
elif a==2 and c==1:
    print("You wins")
elif a==c:
    print("It's a draw")
else:
    print("You typed an invalid number.You lose.")
