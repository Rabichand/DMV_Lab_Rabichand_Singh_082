import networkx as nx
import matplotlib.pyplot as plt

n = int(input("Enter number of vertices (greater than 3): "))

if n <= 3:
    print("Error: Number of vertices must be greater than 3.")
else:
    G = nx.complete_graph(n)

    pos = nx.circular_layout(G)  
    nx.draw(G, pos, with_labels=True, node_size=700, node_color='lightblue')

    plt.title(f"Complete Graph with {n} Vertices")

    plt.show()