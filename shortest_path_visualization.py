import matplotlib.pyplot as plt
import networkx as nx
import matplotlib.animation as animation
from matplotlib.patches import FancyBboxPatch
import numpy as np

def visualize_dijkstra_steps(graph, start):
    """
    Creates a step-by-step visualization of Dijkstra's algorithm.
    """
    # Create a directed graph
    G = nx.DiGraph()
    
    # Add edges from our graph representation
    for vertex, edges in graph.items():
        for neighbor, weight in edges:
            G.add_edge(vertex, neighbor, weight=weight)
    
    # Use spring layout for node positions
    pos = nx.spring_layout(G, seed=42)
    
    # Run Dijkstra's algorithm and record steps
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    previous = {vertex: None for vertex in graph}
    visited = set()
    steps = []
    
    # Priority queue simulation
    pq = [(0, start)]
    
    while pq:
        pq.sort()  # Simple sort instead of heapq for visualization
        current_distance, current_vertex = pq.pop(0)
        
        if current_vertex in visited:
            continue
            
        visited.add(current_vertex)
        steps.append({
            'current': current_vertex,
            'visited': visited.copy(),
            'distances': distances.copy(),
            'queue': [v for _, v in pq]
        })
        
        for neighbor, weight in graph[current_vertex]:
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                pq.append((distance, neighbor))
    
    # Create visualization
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Graph visualization
    ax1.set_title("Graph Visualization", fontsize=14, fontweight='bold')
    ax1.axis('off')
    
    # Draw the graph
    nx.draw_networkx_edges(G, pos, ax=ax1, edge_color='gray', 
                          arrows=True, arrowsize=20, width=2)
    
    # Draw edge labels (weights)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels, ax=ax1)
    
    # Draw nodes
    node_colors = ['lightgreen' if node == start else 'lightblue' for node in G.nodes()]
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                          node_size=700, ax=ax1)
    
    # Draw node labels
    nx.draw_networkx_labels(G, pos, font_size=16, font_weight='bold', ax=ax1)
    
    # Algorithm steps visualization
    ax2.set_title("Dijkstra's Algorithm Steps", fontsize=14, fontweight='bold')
    ax2.axis('off')
    
    # Create text display for algorithm steps
    step_text = ax2.text(0.05, 0.9, '', transform=ax2.transAxes, 
                        fontsize=12, verticalalignment='top',
                        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    # Display final distances
    final_text = ax2.text(0.05, 0.3, '', transform=ax2.transAxes,
                         fontsize=11, verticalalignment='top')
    
    # Format the steps
    step_info = "Algorithm Steps:\n\n"
    for i, step in enumerate(steps):
        step_info += f"Step {i+1}: Processing vertex {step['current']}\n"
        step_info += f"  Visited: {step['visited']}\n"
        step_info += f"  Queue: {step['queue']}\n"
        step_info += f"  Distances: {dict((k, v) for k, v in step['distances'].items() if v != float('infinity'))}\n\n"
    
    step_text.set_text(step_info[:500] + "...")  # Truncate for display
    
    # Display final results
    final_info = "Final Shortest Distances:\n\n"
    for vertex, dist in distances.items():
        if dist != float('infinity'):
            final_info += f"{start} → {vertex}: {dist}\n"
    
    final_text.set_text(final_info)
    
    plt.tight_layout()
    plt.savefig('/workspace/dijkstra_visualization.png', dpi=300, bbox_inches='tight')
    plt.show()


def compare_algorithms():
    """
    Creates a comparison visualization of different shortest path algorithms.
    """
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Algorithm comparison data
    algorithms = ['Dijkstra', 'Bellman-Ford', 'Floyd-Warshall', 'A*']
    
    # Create comparison matrix
    categories = ['Time Complexity', 'Space Complexity', 'Negative Weights', 'Use Case']
    
    data = {
        'Dijkstra': ['O((V+E)log V)', 'O(V)', 'No', 'Single source,\nnon-negative'],
        'Bellman-Ford': ['O(VE)', 'O(V)', 'Yes', 'Single source,\nany weights'],
        'Floyd-Warshall': ['O(V³)', 'O(V²)', 'Yes', 'All pairs'],
        'A*': ['Varies', 'O(V)', 'No', 'Point to point\nwith heuristic']
    }
    
    # Create table
    cell_text = []
    for algo in algorithms:
        cell_text.append(data[algo])
    
    table = ax.table(cellText=cell_text,
                    rowLabels=algorithms,
                    colLabels=categories,
                    cellLoc='center',
                    loc='center',
                    colWidths=[0.2, 0.2, 0.2, 0.3])
    
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1.2, 2)
    
    # Style the table
    for i in range(len(algorithms)):
        table[(i+1, -1)].set_facecolor('#E8F5E9')
        for j in range(len(categories)):
            table[(i+1, j)].set_facecolor('#F5F5F5')
    
    for j in range(len(categories)):
        table[(0, j)].set_facecolor('#2196F3')
        table[(0, j)].set_text_props(color='white', weight='bold')
    
    for i in range(len(algorithms)):
        table[(i+1, -1)].set_facecolor('#2196F3')
        table[(i+1, -1)].set_text_props(color='white', weight='bold')
    
    ax.set_title('Shortest Path Algorithms Comparison', 
                fontsize=16, fontweight='bold', pad=20)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('/workspace/algorithms_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()


# Run the example
if __name__ == "__main__":
    # Sample graph
    graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('A', 4), ('C', 1), ('D', 5)],
        'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
        'D': [('B', 5), ('C', 8), ('E', 2), ('F', 6)],
        'E': [('C', 10), ('D', 2), ('F', 3)],
        'F': [('D', 6), ('E', 3)]
    }
    
    # Create visualizations
    print("Creating Dijkstra's algorithm visualization...")
    visualize_dijkstra_steps(graph, 'A')
    
    print("\nCreating algorithms comparison...")
    compare_algorithms()