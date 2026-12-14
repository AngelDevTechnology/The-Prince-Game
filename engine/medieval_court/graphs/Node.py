
# ==========================================================================================================================
# CLASS NODE
# ==========================================================================================================================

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
    
    def degree(self):
        return len(self.adj)

    def remove_neighbors(self, node):
        if node in self.adj:
            self.adj.remove(node)

    def __str__(self):
        return self.name

    def __repr__(self):
        return self.name

    def __eq__(self, other):
        if isinstance(other, Node):
            return self.name == other.name
        return False

# ==========================================================================================================================
# CLASS NODE
# ==========================================================================================================================