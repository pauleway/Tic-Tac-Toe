import random

class Player:
    def __init__(self, mark):
        self.mark = mark

    def get_move(self, game):
        while True:
            try:
                print("input next move in col, row")
                row, col = input().split(',')
                row = int(row)
                col = int(col)
                if game.position_is_valid(row, col):
                    return (row, col)
                print("You can't go, try again.")
            except : 
                print("Invalid input, try again.")



class AIRandomPlayer:
    def __init__(self, mark):
        self.mark = mark
    
    def get_move(self, game):
        # gather available spaces
        available_spaces = game.get_available_spaces()
        # choose one of those spaces
        row, col = random.choice(available_spaces) 
        # return that choice
        return (row, col)