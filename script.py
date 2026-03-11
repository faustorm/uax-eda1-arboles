import networkx as nx
import matplotlib.pyplot as plt

def is_tree(graph):
    if nx.is_connected(graph) and nx.number_of_edges(graph) == nx.number_of_nodes(graph) - 1:
        return True
    else:
        return False

graph1 = nx.Graph()
graph1.add_edges_from([(1, 2), (1, 3), (2, 4), (2, 5)])
nx.draw(graph1, with_labels=True)
plt.show()
print(f"Grafo 1 {is_tree(graph1)}")

graph2 = nx.Graph()
graph2.add_edges_from([(1, 2), (1, 3), (2, 4), (2, 5),(7,8),(5,6), (6,7)])
nx.draw(graph2, with_labels=True)
plt.show()
print(f"Grafo 2 {is_tree(graph2)}")

graph3 = nx.Graph()
graph3.add_edges_from([(1, 2), (1, 3), (2, 4), (2, 5),(7,8),(5,6), (6,7),(1,4),(2,3),(3,4),(3,8)])
nx.draw(graph3, with_labels=True)
plt.show()
print(f"Grafo 3 {is_tree(graph3)}")

graph4 = nx.Graph()
graph4.add_edges_from([(1, 2), (1, 3), (2, 4), (2, 5),(7,8),(5,6), (6,7),(1,4),(2,3),(3,4),(3,8),(8,9),(6,9)])
nx.draw(graph4, with_labels=True)
plt.show()
print(f"Grafo 4 {is_tree(graph4)}")


numero_nodos = 15
graph5 = nx.complete_graph(range(numero_nodos))
nx.draw(graph5, with_labels=True)
plt.show()
print(f"Grafo 5 {is_tree(graph5)} ")

graph6 = nx.path_graph(10)
nx.draw(graph6, with_labels=True)
plt.show()
print(f"Grafo 6 {is_tree(graph6)} ")