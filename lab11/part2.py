import numpy as np
import matplotlib.pyplot as plt

# Load dataset
data = np.loadtxt("ex2data2.txt", delimiter=",")
X = data[:, 0:2]
y = data[:, 2]


# Sigmoid function
def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))


# Feature mapping
def map_feature(x1, x2):
    degree = 6
    features = [np.ones(len(x1))]

    for i in range(1, degree + 1):
        for j in range(i + 1):
            features.append(
                (x1 ** (i - j)) * (x2 ** j)
            )

    return np.stack(features, axis=1)


# Cost function
def compute_cost(X, y, w, b):
    m = len(y)

    z = np.dot(X, w) + b
    f = sigmoid(z)

    epsilon = 1e-15
    f = np.clip(f, epsilon, 1 - epsilon)

    cost = -np.sum(y * np.log(f) +
                   (1 - y) * np.log(1 - f)) / m

    return cost


# Regularized cost function
def compute_cost_reg(X, y, w, b, lambda_):
    m = len(y)

    cost_without_reg = compute_cost(X, y, w, b)

    reg_cost = (lambda_ / (2 * m)) * np.sum(w ** 2)

    total_cost = cost_without_reg + reg_cost

    return total_cost


# Gradient function
def compute_gradient(X, y, w, b):
    m, n = X.shape

    z = np.dot(X, w) + b
    f = sigmoid(z)

    error = f - y

    dj_dw = np.dot(X.T, error) / m
    dj_db = np.sum(error) / m

    return dj_db, dj_dw


# Regularized gradient function
def compute_gradient_reg(X, y, w, b, lambda_):
    m = len(y)

    dj_db, dj_dw = compute_gradient(X, y, w, b)

    dj_dw = dj_dw + (lambda_ / m) * w

    return dj_db, dj_dw


# Gradient descent
def gradient_descent(X, y, w, b, alpha, iterations, lambda_):
    cost_history = []

    for i in range(iterations):
        dj_db, dj_dw = compute_gradient_reg(
            X, y, w, b, lambda_
        )

        w = w - alpha * dj_dw
        b = b - alpha * dj_db

        cost = compute_cost_reg(X, y, w, b, lambda_)
        cost_history.append(cost)

    return w, b, cost_history


# Prediction function
def predict(X, w, b):
    probabilities = sigmoid(np.dot(X, w) + b)
    return (probabilities >= 0.5).astype(int)


# Graph 1: Original data
def plot_data(X, y):
    plt.figure(figsize=(7, 5))

    plt.scatter(X[y == 1, 0], X[y == 1, 1],
                marker="+", label="Accepted")

    plt.scatter(X[y == 0, 0], X[y == 0, 1],
                marker="o", label="Rejected")

    plt.xlabel("Microchip Test 1")
    plt.ylabel("Microchip Test 2")
    plt.title("Microchip Data")
    plt.legend()
    plt.grid()
    plt.show()


# Graph 2: Nonlinear decision boundary
def plot_decision_boundary(X, y, w, b):
    plt.figure(figsize=(7, 5))

    plt.scatter(X[y == 1, 0], X[y == 1, 1],
                marker="+", label="Accepted")

    plt.scatter(X[y == 0, 0], X[y == 0, 1],
                marker="o", label="Rejected")

    x1_values = np.linspace(-1, 1.2, 150)
    x2_values = np.linspace(-1, 1.2, 150)

    xx, yy = np.meshgrid(x1_values, x2_values)

    grid = np.c_[xx.ravel(), yy.ravel()]

    mapped_grid = map_feature(grid[:, 0], grid[:, 1])

    probabilities = sigmoid(np.dot(mapped_grid, w) + b)

    probabilities = probabilities.reshape(xx.shape)

    plt.contour(xx, yy, probabilities,
                levels=[0.5])

    plt.xlabel("Microchip Test 1")
    plt.ylabel("Microchip Test 2")
    plt.title("Regularized Logistic Regression Decision Boundary")
    plt.legend()
    plt.grid()
    plt.show()


# Graph 3: Cost vs Iterations
def plot_cost(cost_history):
    plt.figure(figsize=(7, 5))

    plt.plot(cost_history)

    plt.xlabel("Iterations")
    plt.ylabel("Cost")
    plt.title("Regularized Cost vs Iterations")
    plt.grid()
    plt.show()


# Show original data
plot_data(X, y)


# Feature mapping
X_mapped = map_feature(X[:, 0], X[:, 1])

print("Original data shape:", X.shape)
print("Mapped data shape:", X_mapped.shape)


# Initialize parameters
np.random.seed(1)

initial_w = np.random.rand(X_mapped.shape[1]) - 0.5
initial_b = 1.0

lambda_ = 0.01

iterations = 10000
alpha = 0.01


# Train model
w, b, cost_history = gradient_descent(
    X_mapped, y, initial_w, initial_b,
    alpha, iterations, lambda_
)


# Show decision boundary
plot_decision_boundary(X, y, w, b)


# Show cost graph
plot_cost(cost_history)


# Calculate accuracy
predictions = predict(X_mapped, w, b)

accuracy = np.mean(predictions == y) * 100

print("Final Cost:", cost_history[-1])
print("Train Accuracy: {:.2f}%".format(accuracy))
print("Regularization parameter:", lambda_)