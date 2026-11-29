'''
class Minimax:
    def __init__(self, tree):
        self.tree = tree

    def minimax(self, node, is_maximizing):
        
        # Base case: If node is a leaf, return its value
        if node not in self.tree:
            return node

        # Maximizer's turn
        if is_maximizing:
            best_value = float('-inf')

            for child in self.tree[node]:
                value = self.minimax(child, False)
                best_value = max(best_value, value)

            return best_value

        # Minimizer's turn
        else:
            best_value = float('inf')

            for child in self.tree[node]:
                value = self.minimax(child, True)
                best_value = min(best_value, value)

            return best_value


# Game tree
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [-1, 4],
    'E': [2, 6],
    'F': [-3, -5],
    'G': [0, 7]
}

#Create object
game = Minimax(tree)

# Run Minimax
result = game.minimax('A', True)

print("Optimal value:", result)

'''

class AlphaBeta:
    def __init__(self, tree):
        self.tree = tree

    def minimax(self, node, alpha, beta, is_maximizing):

        # Base case: Leaf node
        if node not in self.tree:
            return node

        # Maximizer's turn
        if is_maximizing:
            best_value = float('-inf')

            for child in self.tree[node]:

                value = self.minimax(
                    child, alpha, beta, False
                )

                best_value = max(best_value, value)

                alpha = max(alpha, best_value)

                # Pruning condition
                if beta <= alpha:
                    break

            return best_value

        # Minimizer's turn
        else:
            best_value = float('inf')

            for child in self.tree[node]:

                value = self.minimax(
                    child, alpha, beta, True
                )

                best_value = min(best_value, value)

                beta = min(beta, best_value)

                # Pruning condition
                if beta <= alpha:
                    break

            return best_value


# Game tree
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [-1, 4],
    'E': [2, 6],
    'F': [-3, -5],
    'G': [0, 7]
}

# Create object
game = AlphaBeta(tree)

# Initial values of alpha and beta
alpha = float('-inf')
beta = float('inf')

# Run Alpha-Beta Pruning
result = game.minimax('A', alpha, beta, True)

print("Optimal value:", result)

