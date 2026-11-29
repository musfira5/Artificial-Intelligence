'''
# Task 1 ------------Greedy first search
class Greedy:
    def __init__(self):
        self.graph = {
            'Arad': ['Zerind', 'Sibiu', 'Timisoara'],
            'Zerind': ['Arad', 'Oradea'],
            'Oradea': ['Zerind', 'Sibiu'],
            'Sibiu': ['Arad', 'Oradea', 'Fagaras', 'Rimnicu'],
            'Timisoara': ['Arad', 'Lugoj'],
            'Lugoj': ['Timisoara', 'Mehadia'],
            'Mehadia': ['Lugoj', 'Drobeta'],
            'Drobeta': ['Mehadia', 'Craiova'],
            'Craiova': ['Drobeta', 'Rimnicu', 'Pitesti'],
            'Rimnicu': ['Sibiu', 'Craiova', 'Pitesti'],
            'Fagaras': ['Sibiu', 'Bucharest'],
            'Pitesti': ['Rimnicu', 'Craiova', 'Bucharest'],
            'Bucharest': ['Fagaras', 'Pitesti']
        }

        self.h = {
            'Arad': 366, 'Zerind': 374, 'Oradea': 380,
            'Sibiu': 253, 'Timisoara': 329, 'Lugoj': 244,
            'Mehadia': 241, 'Drobeta': 242, 'Craiova': 160,
            'Rimnicu': 193, 'Fagaras': 176, 'Pitesti': 100,
            'Bucharest': 0
        }

    def search(self, start, goal):
        OPEN = [start]
        CLOSED = []
        # stores previous city for each city to reconstruct the path
        parent = {start: None}

        while OPEN:
            # sort OPEN list based on heuristic values
            OPEN.sort(key=lambda x: self.h[x])
            node = OPEN.pop(0)
            CLOSED.append(node)

            print("Visiting:", node)

            if node == goal:
                path = []
                # parent dictionary is used to reconstruct the path from start to goal
                while node is not None:
                    path.append(node)
                    node = parent[node]

                # Arad -> Sibiu -> Fagaras -> Bucharest
                print("Path:", path[::-1])
                return
            # Explore neighbors cities
            for child in self.graph[node]:
                if child not in OPEN and child not in CLOSED:
                    OPEN.append(child)
                    parent[child] = node


obj = Greedy()
obj.search('Arad', 'Bucharest')

'''
'''

# task2 -------------------- A star search

class AStar:
    def __init__(self):
        self.graph = {
            'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
            'Zerind': [('Arad', 75), ('Oradea', 71)],
            'Oradea': [('Zerind', 71), ('Sibiu', 151)],
            'Sibiu': [('Arad', 140), ('Oradea', 151),
                      ('Fagaras', 99), ('Rimnicu', 80)],
            'Timisoara': [('Arad', 118), ('Lugoj', 111)],
            'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
            'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],
            'Drobeta': [('Mehadia', 75), ('Craiova', 120)],
            'Craiova': [('Drobeta', 120), ('Rimnicu', 146),
                        ('Pitesti', 138)],
            'Rimnicu': [('Sibiu', 80), ('Craiova', 146),
                        ('Pitesti', 97)],
            'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
            'Pitesti': [('Rimnicu', 97), ('Craiova', 138),
                        ('Bucharest', 101)],
            'Bucharest': [('Fagaras', 211), ('Pitesti', 101)]
        }

        self.h = {
            'Arad': 366, 'Zerind': 374, 'Oradea': 380,
            'Sibiu': 253, 'Timisoara': 329, 'Lugoj': 244,
            'Mehadia': 241, 'Drobeta': 242, 'Craiova': 160,
            'Rimnicu': 193, 'Fagaras': 176, 'Pitesti': 100,
            'Bucharest': 0
        }

    def search(self, start, goal):
        #open = current city , g(N), path from start to current city
        OPEN = [(start, 0, [start])]
        #lowest cost to reach each city from start
        best = {start: 0}

        while OPEN:
            # x[1] actual cost to reach the city, self.h[x[0]] heuristic cost to reach the goal from the city
            OPEN.sort(key=lambda x: x[1] + self.h[x[0]])
            node, cost, path = OPEN.pop(0)

            if cost != best[node]:
                continue

            print("Visiting:", node)

            if node == goal:
                print("Path:", path)
                print("Total Cost:", cost)
                return

            # Explore neighbors cities
            for child, distance in self.graph[node]:
                new_cost = cost + distance
                # update the best cost to reach the child city if it's not in best or if the new cost is lower than the previous best cost
                if child not in best or new_cost < best[child]:
                    best[child] = new_cost
                    OPEN.append((child, new_cost, path + [child]))


obj = AStar()
obj.search('Arad', 'Bucharest')

'''

# task 3 ------ 8 puzzle 
class Puzzle:
    def __init__(self):
        self.goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    def heuristic(self, state):
        # Count the number of misplaced tiles (excluding the blank tile) h(n)=2 (5,8)
        return sum(state[i] != self.goal[i] and state[i] != 0
                   for i in range(9))

    def search(self, start):
        # OPEN list contains tuples of ( puzzle state, no of moves , path traveled )
        OPEN = [(start, 0, [])]
        CLOSED = set()

        while OPEN:
            # Sort OPEN list based on the sum of the number of moves and the heuristic value
            OPEN.sort(key=lambda x: x[1] + self.heuristic(x[0]))
            state, cost, path = OPEN.pop(0)

            if state in CLOSED:
                continue

            CLOSED.add(state)
            path = path + [state]

            if state == self.goal:
                print("Solution Found!")
                print("Moves:", cost)

               # Print the path in a 3x3 format
                for s in path:
                    print(s[:3])
                    print(s[3:6])
                    print(s[6:])
                    print()
                return
            # blank space 
            blank = state.index(0)

            # Explore possible moves (up, down, left, right)
            for move in [-3, 3, -1, 1]:
                new = blank + move

                if 0 <= new < 9:
                    # Prevent moving left from the leftmost column and right from the rightmost column
                    if move == -1 and blank % 3 == 0:
                        continue
                    if move == 1 and blank % 3 == 2:
                        continue

                    # swap the blank tile with the adjacent tile to create a new state
                    temp = list(state)
                    temp[blank], temp[new] = temp[new], temp[blank]
                    child = tuple(temp)
                    # new state to open
                    if child not in CLOSED:
                        OPEN.append((child, cost + 1, path))


obj = Puzzle()
start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
obj.search(start)