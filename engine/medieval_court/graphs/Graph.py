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
    
class Graph_undirected :
    def __init__(self):
        self.nodes = []
    
    def new_node(self, new):
        a = Node(new)
        self.nodes.append(a)
        return a
    
    def add_edge(self, a, b):
        a.add_neighbors(b)
        b.add_neighbors(a)
    
    def re_init(self):
        for a in self.nodes:
            a.unmark()
    
    def parcour_en_largeur(self, a):
        l = []
        f = []
        f.append(a)
        a.mark()
        while f:
            a = f.pop(0)
            l.append(a.name)
            for v in a.adj:
                if not v.is_marked():
                    v.mark()
                    f.append(v)
        return l
    
    def parcour_en_profondeur(self, a):
        l = []
        a.mark()
        l.append(a.name)
        for v in a.adj:
            if v.is_marked() == False:
                l += self.parcour_en_profondeur(v)
        return l
        
"""
# =========================================================================================================================
#def du graph

graph = Graph_undirected()
a = graph.new_node("A")
b = graph.new_node("B")
c = graph.new_node("C")
d = graph.new_node("D")
e = graph.new_node("E")
f = graph.new_node("F")
g = graph.new_node("G")
h = graph.new_node("H")

graph.add_edge(a, b)
graph.add_edge(a, c)
graph.add_edge(b, d)
graph.add_edge(b, e)
graph.add_edge(c, d)
graph.add_edge(d, e)
graph.add_edge(e, f)
graph.add_edge(e, g)
graph.add_edge(g, h)
graph.add_edge(g, f)

#def du graph
# ==========================================================================================================================
print(graph.parcour_en_profondeur(a))
graph.re_init()
print(graph.parcour_en_largeur(a))
"""