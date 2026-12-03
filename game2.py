import random


def yes():
    print("yes")


def no():
    print("no")


sowal = input("how can i help you ")
answer = random.randint(0, 1)
if answer == 0:
    no()
if answer == 1:
    yes()
