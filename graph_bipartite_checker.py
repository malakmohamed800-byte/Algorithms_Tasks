
from collections import deque

def bipartite_checker(n, graph):
    color = [-1] * n

    for start in range(n):
        if color[start] == -1:
            queue = deque([start])
            color[start] = 0

            while queue:
                node = queue.popleft()

                for neighbor in graph[node]:

                    if color[neighbor] == -1:
                        color[neighbor] = 1 - color[node]
                        queue.append(neighbor)

                    elif color[neighbor] == color[node]:
                        return False, color

    return True, color


# Number of people and conflicts
n = int(input("Enter number of people: "))
m = int(input("Enter number of conflicts: "))

graph = [[] for _ in range(n)]

# Enter conflicts
for i in range(m):
    u, v = map(int, input("Enter two people in conflict: ").split())

    graph[u].append(v)
    graph[v].append(u)

# Check teams
result, color = bipartite_checker(n, graph)

if result:
    print("\nThe graph is Bipartite!")

    print("Team A:")
    for i in range(n):
        if color[i] == 0:
            print(i, end=" ")

    print("\nTeam B:")
    for i in range(n):
        if color[i] == 1:
            print(i, end=" ")

else:
    print("\nThe graph is NOT Bipartite!")
    print("Cannot divide people into two teams without conflicts.")
