from game import TicTacToeGame
from player import Player, AIRandomPlayer

def main():
  game = TicTacToeGame()
  players = [
    Player("X"),
    AIRandomPlayer("O")
  ]

  print(game.welcome)
  game.reset_board()
  game.print_board()
  while True:
    for player in players:
      row, col = player.get_move(game)
      game.mark_board(player.mark, row, col)
    
      game.print_board()
      if game.check_win ( player.mark ):
        print(f"{player.mark} WINS!")
        print("Lets Play Again!!!\n\n\n\n\n\n")
        game.reset_board()

main()