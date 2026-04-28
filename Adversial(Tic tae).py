import math

# Board
b = [' '] * 9

# Winning positions
win = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

# Check winner
def w(p):
    return any(b[i] == b[j] == b[k] == p for i, j, k in win)

# Check if board is full
def full():
    return ' ' not in b

# Minimax function
def mm(maxp):
    if w('X'):
        return 1
    if w('O'):
        return -1
    if full():
        return 0

    best = -math.inf if maxp else math.inf

    for i in range(9):
        if b[i] == ' ':
            b[i] = 'X' if maxp else 'O'
            val = mm(not maxp)
            b[i] = ' '

            if maxp:
                best = max(best, val)
            else:
                best = min(best, val)

    return best

# AI move
def ai():
    best = math.inf
    move = -1

    for i in range(9):
        if b[i] == ' ':
            b[i] = 'O'
            val = mm(True)
            b[i] = ' '

            if val < best:
                best = val
                move = i

    return move

# Display board
def show():
    for i in range(0, 9, 3):
        print(b[i], b[i+1], b[i+2])
    print()

# Game loop
while True:
    show()

    i = int(input("Move(1-9): ")) - 1
    if b[i] != ' ':
        continue

    b[i] = 'X'

    if w('X'):
        show()
        print("You win")
        break

    if full():
        show()
        print("Draw")
        break

    b[ai()] = 'O'

    if w('O'):
        show()
        print("AI wins")
        break

    if full():
        show()
        print("Draw")
        break