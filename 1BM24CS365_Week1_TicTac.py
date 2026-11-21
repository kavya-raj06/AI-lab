b = [" "] * 9
p = "X"

def show():
    print(f"\n{b[0]}|{b[1]}|{b[2]}\n-----\n{b[3]}|{b[4]}|{b[5]}\n-----\n{b[6]}|{b[7]}|{b[8]}\n")

def win(s):
    w = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(b[x] == b[y] == b[z] == s for x, y, z in w)

for _ in range(9):
    show()
    m = int(input(f"Player {p}, choose (0-8): "))
    if b[m] == " ":
        b[m] = p
        if win(p):
            show()
            print(f"Player {p} wins!")
            break
        p = "O" if p == "X" else "X"
    else:
        print("Spot taken, try again.")
else:
    show()
    print("It's a draw!")
