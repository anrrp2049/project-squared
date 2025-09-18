"""
Comprehensive implementation of major shortest path algorithms in Python.
"""

import heapq
from collections import deque
import math


class ShortestPathAlgorithms:
    """
    A collection of shortest path algorithms for weighted graphs.
    """
    
    @staticmethod
    def dijkstra(graph, start):
        """
        Dijkstra's algorithm for single-source shortest paths.
        Time: O((V + E) log V) with min-heap
        Space: O(V)
        
        Args:
            graph: dict of vertex -> [(neighbor, weight), ...]
            start: starting vertex
            
        Returns:
            distances: dict of shortest distances
            previous: dict for path reconstruction
        """
        distances = {vertex: float('infinity') for vertex in graph}
        distances[start] = 0
        previous = {vertex: None for vertex in graph}
        
        # Min heap: (distance, vertex)
        pq = [(0, start)]
        visited = set()
        
        while pq:
            current_dist, current = heapq.heappop(pq)
            
            if current in visited:
                continue
                
            visited.add(current)
            
            for neighbor, weight in graph.get(current, []):
                distance = current_dist + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current
                    heapq.heappush(pq, (distance, neighbor))
        
        return distances, previous
    
    @staticmethod
    def bellman_ford(graph, start):
        """
        Bellman-Ford algorithm for single-source shortest paths.
        Can handle negative weights and detect negative cycles.
        Time: O(VE)
        Space: O(V)
        
        Args:
            graph: dict of vertex -> [(neighbor, weight), ...]
            start: starting vertex
            
        Returns:
            distances: dict of shortest distances (None if negative cycle)
            previous: dict for path reconstruction
        """
        # Initialize distances
        vertices = set(graph.keys())
        for v in graph.values():
            for neighbor, _ in v:
                vertices.add(neighbor)
                
        distances = {vertex: float('infinity') for vertex in vertices}
        distances[start] = 0
        previous = {vertex: None for vertex in vertices}
        
        # Relax edges V-1 times
        for _ in range(len(vertices) - 1):
            for u in graph:
                if distances[u] != float('infinity'):
                    for v, weight in graph[u]:
                        if distances[u] + weight < distances[v]:
                            distances[v] = distances[u] + weight
                            previous[v] = u
        
        # Check for negative cycles
        for u in graph:
            if distances[u] != float('infinity'):
                for v, weight in graph[u]:
                    if distances[u] + weight < distances[v]:
                        print("Graph contains negative cycle!")
                        return None, None
        
        return distances, previous
    
    @staticmethod
    def floyd_warshall(graph):
        """
        Floyd-Warshall algorithm for all-pairs shortest paths.
        Time: O(V³)
        Space: O(V²)
        
        Args:
            graph: dict of vertex -> [(neighbor, weight), ...]
            
        Returns:
            distances: 2D dict of shortest distances between all pairs
            next_vertex: 2D dict for path reconstruction
        """
        # Get all vertices
        vertices = list(set(graph.keys()) | 
                       {n for v in graph.values() for n, _ in v})
        n = len(vertices)
        vertex_to_idx = {v: i for i, v in enumerate(vertices)}
        
        # Initialize distance matrix
        distances = {u: {v: float('infinity') for v in vertices} for u in vertices}
        next_vertex = {u: {v: None for v in vertices} for u in vertices}
        
        # Set direct edges
        for u in graph:
            distances[u][u] = 0
            for v, weight in graph[u]:
                distances[u][v] = weight
                next_vertex[u][v] = v
        
        # Main algorithm
        for k in vertices:
            for i in vertices:
                for j in vertices:
                    if distances[i][k] + distances[k][j] < distances[i][j]:
                        distances[i][j] = distances[i][k] + distances[k][j]
                        next_vertex[i][j] = next_vertex[i][k]
        
        return distances, next_vertex
    
    @staticmethod
    def a_star(graph, start, goal, heuristic):
        """
        A* algorithm for finding shortest path between two nodes.
        Time: Depends on heuristic quality
        Space: O(V)
        
        Args:
            graph: dict of vertex -> [(neighbor, weight), ...]
            start: starting vertex
            goal: target vertex
            heuristic: function(vertex) -> estimated distance to goal
            
        Returns:
            path: list of vertices from start to goal
            distance: total distance
        """
        # f(n) = g(n) + h(n)
        g_score = {vertex: float('infinity') for vertex in graph}
        g_score[start] = 0
        
        f_score = {vertex: float('infinity') for vertex in graph}
        f_score[start] = heuristic(start)
        
        # Priority queue: (f_score, vertex)
        open_set = [(f_score[start], start)]
        closed_set = set()
        previous = {}
        
        while open_set:
            current_f, current = heapq.heappop(open_set)
            
            if current == goal:
                # Reconstruct path
                path = []
                while current in previous:
                    path.append(current)
                    current = previous[current]
                path.append(start)
                path.reverse()
                return path, g_score[goal]
            
            if current in closed_set:
                continue
                
            closed_set.add(current)
            
            for neighbor, weight in graph.get(current, []):
                if neighbor in closed_set:
                    continue
                    
                tentative_g = g_score[current] + weight
                
                if tentative_g < g_score[neighbor]:
                    previous[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + heuristic(neighbor)
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))
        
        return None, float('infinity')  # No path found
    
    @staticmethod
    def reconstruct_path(previous, start, end):
        """
        Helper method to reconstruct path from previous dict.
        """
        path = []
        current = end
        
        while current is not None:
            path.append(current)
            current = previous.get(current)
        
        path.reverse()
        
        if path[0] != start:
            return None
            
        return path
    
    @staticmethod
    def reconstruct_floyd_path(next_vertex, start, end):
        """
        Helper method to reconstruct path from Floyd-Warshall next_vertex dict.
        """
        if next_vertex[start][end] is None:
            return None
            
        path = [start]
        current = start
        
        while current != end:
            current = next_vertex[current][end]
            path.append(current)
            
        return path


# Example usage and testing
def test_algorithms():
    """
    Test all algorithms with sample graphs.
    """
    # Sample graph 1: Basic weighted graph
    graph1 = {
        'A': [('B', 4), ('C', 2)],
        'B': [('A', 4), ('C', 1), ('D', 5)],
        'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
        'D': [('B', 5), ('C', 8), ('E', 2), ('F', 6)],
        'E': [('C', 10), ('D', 2), ('F', 3)],
        'F': [('D', 6), ('E', 3)]
    }
    
    # Sample graph 2: Graph with negative weights
    graph2 = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', -3), ('D', 2)],
        'C': [('D', 4)],
        'D': []
    }
    
    spa = ShortestPathAlgorithms()
    
    print("=" * 60)
    print("TESTING DIJKSTRA'S ALGORITHM")
    print("=" * 60)
    distances, previous = spa.dijkstra(graph1, 'A')
    print("Shortest distances from A:")
    for vertex, dist in sorted(distances.items()):
        if dist != float('infinity'):
            path = spa.reconstruct_path(previous, 'A', vertex)
            print(f"  {vertex}: {dist} (path: {' → '.join(path)})")
    
    print("\n" + "=" * 60)
    print("TESTING BELLMAN-FORD ALGORITHM")
    print("=" * 60)
    distances, previous = spa.bellman_ford(graph2, 'A')
    if distances:
        print("Shortest distances from A (with negative weights):")
        for vertex, dist in sorted(distances.items()):
            if dist != float('infinity'):
                path = spa.reconstruct_path(previous, 'A', vertex)
                print(f"  {vertex}: {dist} (path: {' → '.join(path) if path else 'No path'})")
    
    print("\n" + "=" * 60)
    print("TESTING FLOYD-WARSHALL ALGORITHM")
    print("=" * 60)
    distances, next_vertex = spa.floyd_warshall(graph1)
    print("All-pairs shortest paths:")
    for start in sorted(graph1.keys()):
        for end in sorted(graph1.keys()):
            if start != end and distances[start][end] != float('infinity'):
                path = spa.reconstruct_floyd_path(next_vertex, start, end)
                print(f"  {start} → {end}: {distances[start][end]} "
                      f"(path: {' → '.join(path) if path else 'No path'})")
    
    print("\n" + "=" * 60)
    print("TESTING A* ALGORITHM")
    print("=" * 60)
    
    # Create a simple heuristic (manhattan distance for demonstration)
    # In real applications, this would be based on actual coordinates
    goal = 'F'
    def heuristic(vertex):
        # Simple heuristic: alphabetical distance
        return abs(ord(vertex) - ord(goal))
    
    path, distance = spa.a_star(graph1, 'A', 'F', heuristic)
    if path:
        print(f"A* path from A to F: {' → '.join(path)} (distance: {distance})")
    else:
        print("No path found")
    
    print("\n" + "=" * 60)
    print("PERFORMANCE COMPARISON")
    print("=" * 60)
    print("Algorithm        | Time Complexity | Space | Negative Weights")
    print("-" * 60)
    print("Dijkstra        | O((V+E)log V)   | O(V)  | No")
    print("Bellman-Ford    | O(VE)           | O(V)  | Yes")
    print("Floyd-Warshall  | O(V³)           | O(V²) | Yes")
    print("A*              | Varies          | O(V)  | No")


if __name__ == "__main__":
    test_algorithms()