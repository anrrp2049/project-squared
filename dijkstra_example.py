import heapq

def dijkstra(graph, start):
    """
    Implementation of Dijkstra's algorithm for finding shortest paths.
    
    Args:
        graph: Dictionary where keys are vertices and values are lists of (neighbor, weight) tuples
        start: Starting vertex
    
    Returns:
        distances: Dictionary of shortest distances from start to each vertex
        previous: Dictionary to reconstruct the shortest paths
    """
    # Initialize distances and previous vertices
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    previous = {vertex: None for vertex in graph}
    
    # Priority queue: (distance, vertex)
    pq = [(0, start)]
    visited = set()
    
    while pq:
        current_distance, current_vertex = heapq.heappop(pq)
        
        # Skip if we've already processed this vertex
        if current_vertex in visited:
            continue
            
        visited.add(current_vertex)
        
        # Check neighbors
        for neighbor, weight in graph[current_vertex]:
            distance = current_distance + weight
            
            # If we found a shorter path, update it
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(pq, (distance, neighbor))
    
    return distances, previous


def reconstruct_path(previous, start, end):
    """
    Reconstructs the shortest path from start to end using the previous dictionary.
    """
    path = []
    current = end
    
    while current is not None:
        path.append(current)
        current = previous[current]
    
    path.reverse()
    
    # Check if path exists
    if path[0] != start:
        return None
    
    return path


# Example usage
if __name__ == "__main__":
    # Create a sample graph
    # Graph representation: vertex -> [(neighbor, weight), ...]
    graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('A', 4), ('C', 1), ('D', 5)],
        'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
        'D': [('B', 5), ('C', 8), ('E', 2), ('F', 6)],
        'E': [('C', 10), ('D', 2), ('F', 3)],
        'F': [('D', 6), ('E', 3)]
    }
    
    # Find shortest paths from vertex 'A'
    start_vertex = 'A'
    distances, previous = dijkstra(graph, start_vertex)
    
    print(f"Shortest distances from {start_vertex}:")
    for vertex, distance in distances.items():
        print(f"  {vertex}: {distance}")
    
    print("\nShortest paths:")
    for vertex in graph:
        if vertex != start_vertex:
            path = reconstruct_path(previous, start_vertex, vertex)
            if path:
                print(f"  {start_vertex} → {vertex}: {' → '.join(path)} (distance: {distances[vertex]})")