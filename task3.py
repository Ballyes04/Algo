import networkx as nx
from collections import defaultdict
import matplotlib.pyplot as plt
import time
from collections import deque

def load_data(filename):
    """
    Loads data from a CSV file into a list of dictionaries. Each dictionary represents a row from the file,
    facilitating easier data manipulation and processing.

    Parameters:
    filename (str): The name of the CSV file to load.

    Returns:
    list: A list of dictionaries where each dictionary contains data from one row of the file.
    """
    data = []
    with open(filename, 'r') as file:
        headers = next(file).strip().split(',')
        for line in file:
            values = line.strip().split(',')
            data.append(dict(zip(headers, values)))
    # Additional processing if necessary (e.g., converting data types)
    for trip in data:
        trip['PULocationID'] = int(trip['PULocationID'])
        trip['DOLocationID'] = int(trip['DOLocationID'])
    return data

def build_graph(data):
    """
    Constructs a graph from trip data, with nodes representing locations and edges representing trips between locations.
    Edge weights represent the frequency of trips between locations.

    Parameters:
    data (list): A list of dictionaries representing the trip data.

    Returns:
    networkx.Graph: The constructed graph.
    """
    G = nx.Graph()
    edges = defaultdict(int)
    for trip in data:
        pickup = trip['PULocationID']
        dropoff = trip['DOLocationID']
        if pickup and dropoff:
            # Increment weight for each trip between the same locations
            edges[(pickup, dropoff)] += 1
    for (pickup, dropoff), weight in edges.items():
        G.add_edge(pickup, dropoff, weight=weight)
    return G

def find_connected_components(G):
    """
    Utilizes NetworkX's connected_components function to find all connected components in the graph.
    Each connected component is a subgraph where each node is reachable from any other node in the same component.

    Parameters:
    G (networkx.Graph): The graph.

    Returns:
    list: A list of sets, where each set contains nodes in a connected component.
    """
    return list(nx.connected_components(G))

def dfs(G, start, visited=None):
    """
    Implements Depth-First Search (DFS) to explore the graph recursively from a given start node.
    This function is used to explore and mark all nodes reachable from the starting node.

    Parameters:
    G (networkx.Graph): The graph.
    start: The node from which DFS starts.
    visited (set): A set to keep track of visited nodes.

    Returns:
    set: The set of visited nodes.
    """
    if visited is None:
        visited = set()
    visited.add(start)
    for neighbor in G[start]:
        if neighbor not in visited:
            dfs(G, neighbor, visited)
    return visited

def find_components_with_dfs(G):
    """
    Finds all connected components in the graph using the Depth-First Search algorithm.
    Each component is a maximal set of nodes such that each pair of nodes is connected by a path.

    Parameters:
    G (networkx.Graph): The graph.

    Returns:
    list: A list of components, with each component being a set of nodes.
    """
    visited = set()
    components = []
    for node in G.nodes():
        if node not in visited:
            component = dfs(G, node)
            visited.update(component)
            components.append(component)
    return components

def bfs(G, start):
    """
    Implements Breadth-First Search (BFS) to explore the graph iteratively from a given start node.
    This function is used to explore all nodes at the present depth prior to moving on to nodes at the next depth level.

    Parameters:
    G (networkx.Graph): The graph.
    start: The node from which BFS starts.

    Returns:
    set: The set of visited nodes.
    """
    visited = set()
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        if vertex not in visited:
            visited.add(vertex)
            queue.extend(set(G.neighbors(vertex)) - visited)
    return visited

def find_components_with_bfs(G):
    """
    Finds all connected components in the graph using the Breadth-First Search algorithm.
    This method is particularly useful for finding shortest paths and layers in large graphs.

    Parameters:
    G (networkx.Graph): The graph.

    Returns:
    list: A list of components, with each component being a set of nodes.
    """
    visited = set()
    components = []
    for node in G.nodes():
        if node not in visited:
            component = bfs(G, node)
            visited.update(component)
            components.append(component)
    return components

def plot_graph(G):
    """
    Plots the graph using Matplotlib and NetworkX. Nodes are plotted as points and edges are drawn between them.
    Edge weights are represented by the thickness of the edges.

    Parameters:
    G (networkx.Graph): The graph to plot.
    """
    plt.figure(figsize=(15, 15))
    pos = nx.spring_layout(G, k=1, iterations=50)

    # Draw the nodes and edges
    nx.draw_networkx_nodes(G, pos, node_color='skyblue', node_size=400)
    edge_widths = [G[u][v]['weight'] / 10 for u, v in G.edges()]
    nx.draw_networkx_edges(G, pos, width=edge_widths)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
    nx.draw_networkx_labels(G, pos, font_size=10)
    
    plt.axis('off')
    plt.show()

def main():
    data = load_data('nyc_dataset_small.txt')
    G = build_graph(data)
    components = find_connected_components(G)
    print("Number of connected components:", len(components))
    plot_graph(G)

     # Timing different methods for finding connected components
    start_time = time.time()
    components_nx = find_connected_components(G)
    nx_time = time.time() - start_time
    print("Time of execution for finding NetworkX connected components: ", nx_time)

    # Using DFS to find connected components
    start_time = time.time()
    components_dfs = find_components_with_dfs(G)
    dfs_time = time.time() - start_time
    print("Time of execution for finding DFS connected components: ", dfs_time)

    # Using BFS to find connected components
    start_time = time.time()
    components_bfs = find_components_with_bfs(G)
    bfs_time = time.time() - start_time
    print("Time of execution for finding BFS connected components: ", bfs_time)

if __name__ == "__main__":
    main()
