import numpy as np
import matplotlib.pyplot as plt

# Load dataset
data = np.loadtxt("ex2data1.txt", delimiter=",")
X = data[:, 0:2]
y = data[:, 2]

# Sigmoid function
def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))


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


# Gradient function
def compute_gradient(X, y, w, b):
    m, n = X.shape

    z = np.dot(X, w) + b
    f = sigmoid(z)

    error = f - y

    dj_dw = np.dot(X.T, error) / m
    dj_db = np.sum(error) / m

    return dj_db, dj_dw


# Gradient descent
def gradient_descent(X, y, w, b, alpha, iterations):
    cost_history = []

    for i in range(iterations):
        dj_db, dj_dw = compute_gradient(X, y, w, b)

        w = w - alpha * dj_dw
        b = b - alpha * dj_db

        cost = compute_cost(X, y, w, b)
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
                marker="+", label="Admitted")

    plt.scatter(X[y == 0, 0], X[y == 0, 1],
                marker="o", label="Not Admitted")

    plt.xlabel("Exam 1 score")
    plt.ylabel("Exam 2 score")
    plt.title("Student Admission Data")
    plt.legend()
    plt.grid()
    plt.show()


# Graph 2: Decision boundary
def plot_decision_boundary(X, y, w, b):
    plt.figure(figsize=(7, 5))

    plt.scatter(X[y == 1, 0], X[y == 1, 1],
                marker="+", label="Admitted")

    plt.scatter(X[y == 0, 0], X[y == 0, 1],
                marker="o", label="Not Admitted")

    x_values = np.linspace(X[:, 0].min(), X[:, 0].max(), 100)

    if abs(w[1]) > 1e-12:
        y_values = -(w[0] * x_values + b) / w[1]
        plt.plot(x_values, y_values, label="Decision Boundary")

    plt.xlabel("Exam 1 score")
    plt.ylabel("Exam 2 score")
    plt.title("Logistic Regression Decision Boundary")
    plt.legend()
    plt.grid()
    plt.show()


# Graph 3: Cost vs Iterations
def plot_cost(cost_history):
    plt.figure(figsize=(7, 5))

    plt.plot(cost_history)

    plt.xlabel("Iterations")
    plt.ylabel("Cost")
    plt.title("Cost vs Iterations")
    plt.grid()
    plt.show()


# Show original data
plot_data(X, y)


# Initialize parameters
np.random.seed(1)

initial_w = 0.01 * (np.random.rand(2) - 0.5)
initial_b = -8

iterations = 10000
alpha = 0.001


# Train model
w, b, cost_history = gradient_descent(
    X, y, initial_w, initial_b,
    alpha, iterations
)


# Show decision boundary
plot_decision_boundary(X, y, w, b)


# Show cost graph
plot_cost(cost_history)


# Calculate accuracy
predictions = predict(X, w, b)

accuracy = np.mean(predictions == y) * 100

print("Final Cost:", cost_history[-1])
print("Train Accuracy: {:.2f}%".format(accuracy))
print("Weights:", w)
print("Bias:", b)