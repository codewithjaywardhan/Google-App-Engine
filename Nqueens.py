def is_safe(board,row,col,n):

    for i in range(row):

        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    
    return True

def print_board(board,n):

    for i in range(n):

        row = ['.'] * n
        row[board[i]] = 'Q'

        print(" ".join(row))

    print()

def solve(row,board,n):

    if row == n:
        print("\nSolution: ")
        print_board(board,n)

    for col in range(n):

        if is_safe(board,row,col,n):

            board[row] = col

            solve(row + 1,board,n)

n = int(input("Enter n: "))

board = [-1] * n

solve(0,board,n)