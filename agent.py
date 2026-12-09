from node import Node
from board import SIZE

class Agent:
    #opponent is another agent's board, board is its own board
    def __init__(self, opponent, board):
        self.opponent=opponent
        self.board=board
        state = set()
        enemy_state = set()
        #shouldnt be tuples but we ball
        #white starting set
        if board.get(4,4): 
            state.add((3,3))
            state.add((4,4))
            enemy_state.add((3,4))
            enemy_state.add((4,3))
        #black starting set
        else: 
            state.add((3,4))
            state.add((4,3))
            enemy_state.add((3,3))
            enemy_state.add((4,4))
            
        self.enemy_set=enemy_state
        self.set_=state
        #map of functions / directions
        #U D L R DRU DLU DDR DDL
        self.moves={}
    #move/search actions

    #find cardinal spots, return bit-string in available spots U,D,L,R
    def up(self, x, y):
        y0 = y-1
        return str(y0 >= 0 and not (self.board.get(x, y0) or self.opponent.get(x, y0)))
    def down(self, x, y):
        y0 = y+1
        return str(y0 <= SIZE and not (self.board.get(x, y0) or self.opponent.get(x, y0)))
    def left(self, x, y):
        x0 = x-1
        return str(x0 - 1 >= 0 and not (self.board.get(x0, y) or self.opponent.get(x0, y)))
    def right(self, x, y):
        x0 = x+1
        return str(x0 <= SIZE and not (self.board.get(x0, y) or self.opponent.get(x0, y)))
    def UDLR(self, x, y):
        return (f"{self.up(x,y),self.down(x,y),self.left(x,y),self.right(x,y)}")
            
    #find diag spots, return bit-string in available spots DRU, DLU, DDR, DDL
    def DRU(self, x, y):
        x0 = x+1
        y0 = y-1
        return str(y0 >= 0 and not (self.board.get(x0, y0) or self.opponent.get(x0, y0)))
    def DLU(self, x, y):
        x0 = x-1
        y0 = y-1
        return str(x0 <= SIZE and not (self.board.get(x0, y0) or self.opponent.get(x0, y0)))
    def DDR(self, x, y):
        x0 = x+1
        y0 = y+1
        return str(y0 >= 0 and not (self.board.get(x0, y0) or self.opponent.get(x0, y0)))
    def DDL(self, x, y):
        x0 = x-1
        y0 = y+1
        return str(y0 <= SIZE and not (self.board.get(x0, y0) or self.opponent.get(x0, y0)))
    def diags(self, x, y):
        return (f"{DRU(x,y),DLU(x,y),DDR(x,y),DDL(x,y)}")

    #return valid position or none if no possible move
    def send_move(self):
        #iterate over enemy positions in enemy set, check diags + UDLR for all
        #possible valid moves. for now, pick one at random and ensure the two
        #dumb ai can finish a game without making an illegal move

        #
        enemy_pos = [(a,b) for (x,y) in self.enemy_set if opponent.get(x,y)]
        
        #right now this just picks the first available option, but in the future
        #it should create child nodes for each direction in each available scenario
        available = [(UDLR(x,y), diags(x,y)) for (x,y) in enemy_pos]
        
        for tuple_ in available:
            #cardinal, diagonal dirs with valid moves
            for (card, diag) in tuple_:
                pass
    def play(self):
        
