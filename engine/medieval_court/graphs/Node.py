class Node:
    def __init__(self, name):
        self.name = name
        self.adj = []
        self.flag = False
    
    def deg_plus(self):
        return len(self.adj)
    
    def neighbors(self):
        return self.adj
    
    def mark(self):
        self.flag = True
    
    def unmark(self):
        self.flag = False
    
    def is_marked(self):
        return self.flag
    
    def add_neighbors(self, new):
        if new not in self.adj:
            self.adj.append(new)