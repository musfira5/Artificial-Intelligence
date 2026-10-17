class Graph:
    def __init__(self):
        self.V=14
        self.adj = {}
        self.visited = []

        nodes = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N']

        for node in nodes:
            self.adj[node] = []

    def addEdge(self,v,w):
        self.adj[v].append(w)

    def DFS(self,start,goal):
        self.goal = goal
        stack = [start]

        print("DFS Traversal ")

        while stack:
            v = stack.pop()

            if v not in  self.visited:
                self.visited.append(v)
                print(v,end=" ")


                if v == goal:
                    print("\nGoal found!")
                    return 


                for i in self.adj[v]:
                    if i not in self.visited:
                        stack.append(i)
      
        print("\nGoal not found!")


g = Graph()

g.addEdge('A','B')
g.addEdge('A','F')
g.addEdge('A','D')
g.addEdge('A','E')
                                                  
g.addEdge('B','K')   
g.addEdge('B','J')     

g.addEdge('D','G') 

g.addEdge('E','C')     
g.addEdge('E','H')                         
g.addEdge('E','I')  

g.addEdge('K','N')     
g.addEdge('K','M') 

g.addEdge('I','L')     

  
g.DFS('A','G')   
                            
