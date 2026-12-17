from .Node import Node

# =========================================================================================================================
# CLASS DIRECTED GRAPH
# =========================================================================================================================



class Graph_directed :
    def __init__(self):
        self.nodes = []
    
    def new_node(self, new):
        a = Node(new)
        self.nodes.append(a)
        return a
    
    def add_edge(self, a, b):
        a.add_neighbors(b)
    
    def re_init(self):
        for a in self.nodes:
            a.unmark()

    
    def breadth_first_search(self, a):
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
        self.re_init()
        return l
    
    def depth_first_search(self, a):
        def _dfs(noeud):
            l = []
            noeud.mark()
            l.append(noeud.name)
            for v in noeud.adj:
                if not v.is_marked():
                    l += _dfs(v)
            return l

        resultat = _dfs(a)
        self.re_init()
        return resultat

    def __str__(self):
        return f"Graph_directed with nodes: {self.nodes}" 

# =========================================================================================================================
# CLASS DIRECTED GRAPH
# =========================================================================================================================
        
"""
# =========================================================================================================================
#def du graph

graph = Graph_directed()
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

assert graph.depth_first_search(a) == ['A', 'B', 'D', 'E', 'F', 'G', 'H', 'C']
graph.re_init()
assert graph.breadth_first_search(a) == ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
"""