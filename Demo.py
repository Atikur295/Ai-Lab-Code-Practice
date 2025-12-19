# Graph Coloring using Backtracking
# Reads input from a file

def is_safe(vertex, graph, colors, color):
    """
    Check if it is safe to assign the color to the given vertex
    """
    for neighbor in graph[vertex]:
        if colors[neighbor] == color:
            return False
    return True


def graph_coloring_util(vertex, graph, colors, N, K):
    """
    Recursive backtracking function
    """
    # If all vertices are colored
    if vertex == N:
        return True

    # Try all colors
    for color in range(1, K + 1):
        if is_safe(vertex, graph, colors, color):
            colors[vertex] = color

            # Recur for next vertex
            if graph_coloring_util(vertex + 1, graph, colors, N, K):
                return True

            # Backtrack
            colors[vertex] = 0

    return False


def graph_coloring(filename):
    """
    Main function to read file and solve graph coloring
    """
    with open(filename, "r") as file:
        N, M, K = map(int, file.readline().split())

        # Create adjacency list
        graph = [[] for _ in range(N)]

        for _ in range(M):
            u, v = map(int, file.readline().split())
            graph[u].append(v)
            graph[v].append(u)

    # Initialize color array
    colors = [0] * N

    # Solve using backtracking
    if graph_coloring_util(0, graph, colors, N, K):
        print(f"Coloring Possible with {K} Colors")
        print("Color Assignment:", colors)
    else:
        print(f"Coloring Not Possible with {K} Colors")


# ==============================
# Program Execution Starts Here
# ==============================
if __name__ == "__main__":
    # Change filename as needed
    graph_coloring("input.txt")
