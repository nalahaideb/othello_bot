from board import Board

class Node:
    def __init__(self, board, children=None):
        self.board = board
        self.children = children if children is not None else []

    def is_leaf(self):
        return not self.children
    
    def add_child(self, child):
        if isinstance(child, Board):
            child = Node(child)
        self.children.append(child)
        return child

    def find(self, board):
        if self.board == board:
            return self
        for child in self.children:
            found = child.find(board)
            if found is not None:
                return found
        return None

    def parent(self, target):
        for child in self.children:
            if child is target:
                return self
        for child in self.children:
            found = child.parent(target)
            if found is not None:
                return found
        return None

    def collect_inorder(self, out=None):
        if out is None:
            out = []
        mid = len(self.children) // 2
        for child in self.children[:mid]:
            child.collect_inorder(out)
        out.append(self)
        for child in self.children[mid:]:
            child.collect_inorder(out)
        return out

    def max(self):
        candidates = [self] + [child.max() for child in self.children]
        return max(candidates, key=lambda n: n.board.count())

    def min(self):
        candidates = [self] + [child.min() for child in self.children]
        return min(candidates, key=lambda n: n.board.count())
    
    def get(self, x, y):
        return self.board.get(x,y)
    
    def __repr__(self):
        return f"Node(pieces={self.board.count()}, children={len(self.children)})"
