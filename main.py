
board = [
      ['_','_','_'],
      ['_','_','_'],
      ['_','_','_']
    ]

def print_board():
  # 1. Print the board
  for row in board:
    for x in row: 
      print(x,end=" ")
    print()

# print_board()


def main():
  print("TIC-TAC-TOE!")
  mark = "X"
  while True: 
    print("input next move in col, row (Ex: 1,0)")
    # 2. get input from the users, and store it in row, col
    row, col = input().split(",")
    row = int(row)
    col = int(col)
    # 3. set the value of the board at the row & col, to mark
    board[row][col] = mark
    # 4. print the board out
    print_board()
    # 5. switch the mark for the next player
    if mark == "X":
      mark = "O" 
    else:
      mark = "X"
# Run the game. . . 
main()
