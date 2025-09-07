import random


computer_namber = random.randint(10 , 40)

for i in range (10):

    user_number = int (input())

    if computer_namber == user_number:
        print("barikala")
        print("you win")
        break

    elif computer_namber > user_number:
        print ("boro bala")
        print("go up")

    elif computer_namber <user_number:
        print("bia paeen")
        print ("go down")


