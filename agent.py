from node import Node
from board import SIZE

#      U  D  L  R  DRU DLU DDR DDL
# bit: 7  6  5  4   3   2   1   0
U, D, L, R, DRU, DLU, DDR, DDL = (1 << i for i in range(7, -1, -1))

#(dx, dy) step for each direction (UDLR, diags)
DELTAS = [(-1, 1), (1, 1), (-1, -1), (1, -1), (1, 0), (-1, 0), (0, 1), (0, -1)]

class Agent:
    #opponent is another agent's board, root is its own board
    def __init__(self, opponent, root, depth=0):
        self.depth=depth
        self.opponent=opponent
        self.root=root
        state = set()
        enemy_state = set()
        #shouldnt be tuples but we ball
        #white starting set
        if root.get(4,4):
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
        #table of direction checks, indexed by bit number (same order as DELTAS)
        #DDL DDR DLU DRU R L D U
        self.checks = [
            self.DDL, self.DDR, self.DLU, self.DRU,
            self.right, self.left, self.down, self.up,
        ]
    #move/search actions

    #find cardinal spots U,D,L,R
    def up(self, x, y):
        y0 = y-1
        return y0 >= 0 and not (self.root.get(x, y0) or self.opponent.get(x, y0))
    def down(self, x, y):
        y0 = y+1
        return y0 <= SIZE and not (self.root.get(x, y0) or self.opponent.get(x, y0))
    def left(self, x, y):
        x0 = x-1
        return x0 - 1 >= 0 and not (self.root.get(x0, y) or self.opponent.get(x0, y))
    def right(self, x, y):
        x0 = x+1
        return x0 <= SIZE and not (self.root.get(x0, y) or self.opponent.get(x0, y))

    #find diag spots DRU, DLU, DDR, DDL
    def DRU(self, x, y):
        x0 = x+1
        y0 = y-1
        return y0 >= 0 and not (self.root.get(x0, y0) or self.opponent.get(x0, y0))
    def DLU(self, x, y):
        x0 = x-1
        y0 = y-1
        return x0 <= SIZE and not (self.root.get(x0, y0) or self.opponent.get(x0, y0))
    def DDR(self, x, y):
        x0 = x+1
        y0 = y+1
        return y0 >= 0 and not (self.root.get(x0, y0) or self.opponent.get(x0, y0))
    def DDL(self, x, y):
        x0 = x-1
        y0 = y+1
        return y0 <= SIZE and not (self.root.get(x0, y0) or self.opponent.get(x0, y0))

    #bitmask of open directions around (x, y), i.e. 0b00001111 = all diagonals open
    def open_dirs(self, x, y):
        mask = 0
        for i in range(8):
            if self.checks[i](x, y):
                mask |= 1 << i
        return mask

    #spawn a child node for every open opponent square, return the first one or None (for now, ai is only picking first move in the mask)
    def send_move(self):
        #iterate over enemy positions in enemy set, check diags + UDLR for all
        #possible valid moves. for now, pick one at random and ensure the two
        #dumb ai can finish a game without making an illegal move
        enemy_pos = [(x,y) for (x,y) in self.enemy_set if self.opponent.get(x,y)]

        #spawn another child instance to analyze other potential moves, each node
        #is only analyzing one move
        spawned = []
        for (x,y) in enemy_pos:
            mask = self.open_dirs(x, y)
            while mask:
                #lowest set bit
                low = mask & -mask
                #its index, 0..7
                i = low.bit_length() - 1
                #clear that bit
                mask &= mask - 1            
                dx, dy = DELTAS[i]
                child = self.root.board.copy()
                child.set(x + dx, y + dy)
                spawned.append(self.root.add_child(child))

        #right now this just picks the first available option
        if spawned:
            return spawned[0]
        return None

    def play(self):
        pass
