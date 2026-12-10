from node import Node
from board import SIZE, FULL, search_dir

#search_dir steps over square indices = (row * SIZE + col)
#up, down, left, right, up-right, up-left, down-right, down-left
STEPS = [-SIZE, SIZE, -1, 1, -SIZE + 1, -SIZE - 1, SIZE + 1, SIZE - 1]

#lookahead max for search,
#depth 0 = agents turn (max)
#odd = opponents turn (min)
MAX_DEPTH = 3

CORNERS = {0, SIZE - 1, SIZE * (SIZE - 1), SIZE * SIZE - 1}

#priority is given to corners > walls > any other spot
#lower score is better
def priority(n):
    if n in CORNERS:
        return 0
    r, c = n // SIZE, n % SIZE
    return 1 + min(r, c, SIZE - 1 - r, SIZE - 1 - c)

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
        
    #===================move/search actions==========================

    #bitmask of the opponent pieces a piece on square n would flip
    #scanning from current pos to SIZE - dir and seeing > 1 piece followed by
    #our own piece ensures a legal move, otherwise move is illegal
    def flips(self, n):
        agent_ = self.root.board.bits
        opp = self.opponent.board.bits

        #off the board or already taken, cant be valid and shift > -1
        if not 0 <= n < SIZE * SIZE or (agent_ | opp) >> n & 1:
            return 0
        
        flipped = 0
        
        for step in STEPS:
            line = 0
            
            for sq in search_dir(n, step):
                if opp >> sq & 1:
                    line |= 1 << sq
                    continue

                if line and agent_ >> sq & 1:
                    flipped |= line
                #empty square, or piece with nothing trapped
                break
        return flipped

    #spawn a child node for every legal square next to an
    #opponent piece, return them all
    def spawn_children(self):

        spawned = []
        seen = 0
        
        #enemy pieces come from opponent bits
        bits = self.opponent.board.bits & FULL
        while bits:

            #lowest set bit = an opponent piece
            #also its index
            e = (bits & -bits).bit_length() - 1

            #clear bit
            bits &= bits - 1

            for step in STEPS:
                line = search_dir(e, step)

                if not line:
                    continue
                n = line[0]
                sq = 1 << n
                if seen & sq:
                    continue
                seen |= sq
                f = self.flips(n)

                if not f:
                    continue

                #new board from child node
                child = self.root.board.copy()
                child.bits |= sq | f
                spawned.append(self.root.add_child(child))
        return spawned

    #leaf score from the depth-0 agent
    #root 
    def value(self):
        diff = self.root.board.count() - self.opponent.board.count()

        if self.depth % 2 == 0:
            return diff
        return -diff

    #minimax, returns tuple of (value, best child)
    def search(self):
        maximizing = self.depth % 2 == 0

        if self.depth >= MAX_DEPTH:
            return self.value(), None
        children = self.spawn_children()

        if not children:
            return self.value(), None

        if self.depth == 0:
            #keep best priority tier
            empty = ~(self.root.board.bits | self.opponent.board.bits)
            ranks = [priority((c.board.bits & empty).bit_length() - 1) for c in children]
            top = min(ranks)
            children = [c for c, r in zip(children, ranks) if r == top]
            
        best_val, best_child = None, None
        
        #opponent max
        for child in children:
            opp = self.opponent.board.copy()
            opp.bits &= ~child.board.bits
            reply = Agent(child, Node(opp), self.depth + 1)
            val, _ = reply.search()

            if best_val is None or (val > best_val if maximizing else val < best_val):
                best_val, best_child = val, child
        return best_val, best_child

    #return the best child node found by search(), or none for no move
    def send_move(self):
        _, child = self.search()
        return child

    def play(self):
        child = self.send_move()

        if child is None:
            return False

        #apply updates to opponents board if child node found a legal move
        self.root.board.bits = child.board.bits
        self.opponent.board.bits &= ~child.board.bits
        self.root.children = []
        return True
