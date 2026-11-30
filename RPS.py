import random as r
l = ["R","P","S"]
w = [0,1,2]

### ROCK PAPER SCISSOR GAME

while True:
    i  =  input("R/P/S:").upper()
    if i in l:
        c = r.choice(l)
        print("computer : ",c)
        if l.index(i) == l.index(c):
            print("Draw")
        elif l.index(i)-l.index(c) in [1,-2]:
            print("You Win")
        else:
            print("You Lost")
    elif i == "Q":
        break
    else:
        print("please enter only R/P/S")
        