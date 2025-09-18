"""
Real-world applications of shortest path algorithms.
"""

import heapq
import random
from datetime import datetime, timedelta


class RealWorldApplications:
    """
    Demonstrates practical applications of shortest path algorithms.
    """
    
    @staticmethod
    def gps_navigation():
        """
        Simulates GPS navigation using Dijkstra's algorithm.
        """
        print("\n" + "="*60)
        print("GPS NAVIGATION SYSTEM")
        print("="*60)
        
        # Road network: intersection -> [(next_intersection, distance_km, time_minutes)]
        road_network = {
            'Home': [('Main_St', 2, 5), ('Park_Ave', 3, 8)],
            'Main_St': [('Home', 2, 5), ('Downtown', 5, 12), ('Highway_Entry', 3, 6)],
            'Park_Ave': [('Home', 3, 8), ('School', 2, 6), ('Shopping_Mall', 4, 10)],
            'Downtown': [('Main_St', 5, 12), ('Office', 1, 3), ('Restaurant', 2, 5)],
            'Highway_Entry': [('Main_St', 3, 6), ('Airport', 15, 20), ('Office', 8, 15)],
            'School': [('Park_Ave', 2, 6), ('Library', 1, 4)],
            'Shopping_Mall': [('Park_Ave', 4, 10), ('Restaurant', 3, 8)],
            'Office': [('Downtown', 1, 3), ('Highway_Entry', 8, 15)],
            'Restaurant': [('Downtown', 2, 5), ('Shopping_Mall', 3, 8)],
            'Library': [('School', 1, 4), ('Downtown', 3, 10)],
            'Airport': [('Highway_Entry', 15, 20)]
        }
        
        def find_shortest_route(network, start, end, optimize='distance'):
            """Find shortest route optimizing for distance or time."""
            graph = {}
            for location, connections in network.items():
                graph[location] = []
                for dest, distance, time in connections:
                    weight = distance if optimize == 'distance' else time
                    graph[location].append((dest, weight))
            
            # Run Dijkstra
            distances = {vertex: float('infinity') for vertex in graph}
            distances[start] = 0
            previous = {vertex: None for vertex in graph}
            pq = [(0, start)]
            
            while pq:
                current_dist, current = heapq.heappop(pq)
                
                if current == end:
                    break
                    
                for neighbor, weight in graph.get(current, []):
                    distance = current_dist + weight
                    if distance < distances[neighbor]:
                        distances[neighbor] = distance
                        previous[neighbor] = current
                        heapq.heappush(pq, (distance, neighbor))
            
            # Reconstruct path
            path = []
            current = end
            while current is not None:
                path.append(current)
                current = previous.get(current)
            path.reverse()
            
            return path, distances[end]
        
        # Example routes
        start, end = 'Home', 'Airport'
        
        # Find shortest distance route
        path_dist, total_dist = find_shortest_route(road_network, start, end, 'distance')
        print(f"\nShortest distance route from {start} to {end}:")
        print(f"Route: {' → '.join(path_dist)}")
        print(f"Total distance: {total_dist} km")
        
        # Find fastest route
        path_time, total_time = find_shortest_route(road_network, start, end, 'time')
        print(f"\nFastest route from {start} to {end}:")
        print(f"Route: {' → '.join(path_time)}")
        print(f"Total time: {total_time} minutes")
    
    @staticmethod
    def network_routing():
        """
        Simulates network packet routing using Bellman-Ford algorithm.
        """
        print("\n" + "="*60)
        print("NETWORK PACKET ROUTING")
        print("="*60)
        
        # Network topology: router -> [(next_router, latency_ms, bandwidth_mbps)]
        network = {
            'Router_A': [('Router_B', 10, 100), ('Router_C', 15, 50)],
            'Router_B': [('Router_A', 10, 100), ('Router_D', 5, 200), ('Router_E', 20, 75)],
            'Router_C': [('Router_A', 15, 50), ('Router_F', 25, 150)],
            'Router_D': [('Router_B', 5, 200), ('Router_G', 8, 100)],
            'Router_E': [('Router_B', 20, 75), ('Router_G', 12, 80), ('Router_H', 18, 60)],
            'Router_F': [('Router_C', 25, 150), ('Router_H', 30, 40)],
            'Router_G': [('Router_D', 8, 100), ('Router_E', 12, 80), ('Router_H', 6, 120)],
            'Router_H': [('Router_E', 18, 60), ('Router_F', 30, 40), ('Router_G', 6, 120)]
        }
        
        def find_best_path(network, source, destination):
            """Find best path considering latency (can handle network issues)."""
            # Create graph with latency as weights
            graph = {}
            for router, connections in network.items():
                graph[router] = []
                for next_router, latency, bandwidth in connections:
                    # Simulate some network issues (negative weights for preferred paths)
                    if bandwidth > 150:  # High bandwidth paths get bonus
                        adjusted_latency = latency - 5
                    else:
                        adjusted_latency = latency
                    graph[router].append((next_router, adjusted_latency))
            
            # Run Bellman-Ford (can handle negative weights)
            vertices = set(graph.keys())
            distances = {vertex: float('infinity') for vertex in vertices}
            distances[source] = 0
            previous = {vertex: None for vertex in vertices}
            
            # Relax edges
            for _ in range(len(vertices) - 1):
                for u in graph:
                    if distances[u] != float('infinity'):
                        for v, weight in graph[u]:
                            if distances[u] + weight < distances[v]:
                                distances[v] = distances[u] + weight
                                previous[v] = u
            
            # Reconstruct path
            path = []
            current = destination
            while current is not None:
                path.append(current)
                current = previous.get(current)
            path.reverse()
            
            return path, distances[destination]
        
        source, dest = 'Router_A', 'Router_H'
        path, total_latency = find_best_path(network, source, dest)
        
        print(f"\nOptimal routing path from {source} to {dest}:")
        print(f"Path: {' → '.join(path)}")
        print(f"Total latency: {total_latency} ms")
        
        # Simulate packet trace
        print("\nPacket trace:")
        for i in range(len(path)-1):
            current, next_hop = path[i], path[i+1]
            for dest, latency, bandwidth in network[current]:
                if dest == next_hop:
                    print(f"  {current} → {next_hop}: {latency}ms latency, {bandwidth}Mbps bandwidth")
    
    @staticmethod
    def social_network_analysis():
        """
        Finds shortest connection paths in social networks using BFS (unweighted).
        """
        print("\n" + "="*60)
        print("SOCIAL NETWORK ANALYSIS")
        print("="*60)
        
        # Social network connections
        social_network = {
            'Alice': ['Bob', 'Charlie', 'David'],
            'Bob': ['Alice', 'Eve', 'Frank'],
            'Charlie': ['Alice', 'Grace'],
            'David': ['Alice', 'Henry'],
            'Eve': ['Bob', 'Isabel', 'Jack'],
            'Frank': ['Bob', 'Grace', 'Kate'],
            'Grace': ['Charlie', 'Frank', 'Laura'],
            'Henry': ['David', 'Isabel'],
            'Isabel': ['Eve', 'Henry', 'Mike'],
            'Jack': ['Eve', 'Kate'],
            'Kate': ['Frank', 'Jack', 'Laura'],
            'Laura': ['Grace', 'Kate', 'Mike'],
            'Mike': ['Isabel', 'Laura']
        }
        
        def find_connection_path(network, person1, person2):
            """Find shortest connection path between two people (BFS)."""
            if person1 == person2:
                return [person1], 0
            
            visited = {person1}
            queue = [(person1, [person1])]
            
            while queue:
                current, path = queue.pop(0)
                
                for friend in network.get(current, []):
                    if friend not in visited:
                        visited.add(friend)
                        new_path = path + [friend]
                        
                        if friend == person2:
                            return new_path, len(new_path) - 1
                        
                        queue.append((friend, new_path))
            
            return None, -1
        
        # Find connections
        person1, person2 = 'Alice', 'Mike'
        path, degrees = find_connection_path(social_network, person1, person2)
        
        if path:
            print(f"\nConnection path from {person1} to {person2}:")
            print(f"Path: {' → '.join(path)}")
            print(f"Degrees of separation: {degrees}")
            
            # Show the connections
            print("\nConnection details:")
            for i in range(len(path)-1):
                print(f"  {path[i]} is connected to {path[i+1]}")
        else:
            print(f"\nNo connection found between {person1} and {person2}")
        
        # Find all reachable people within N degrees
        def find_network_reach(network, person, max_degrees):
            """Find all people reachable within N degrees."""
            reachable = {0: {person}}
            visited = {person}
            current_level = {person}
            
            for degree in range(1, max_degrees + 1):
                next_level = set()
                for current in current_level:
                    for friend in network.get(current, []):
                        if friend not in visited:
                            visited.add(friend)
                            next_level.add(friend)
                
                if next_level:
                    reachable[degree] = next_level
                current_level = next_level
            
            return reachable
        
        max_degrees = 3
        reachable = find_network_reach(social_network, 'Alice', max_degrees)
        
        print(f"\n{person1}'s network reach (up to {max_degrees} degrees):")
        for degree, people in reachable.items():
            if people:
                print(f"  {degree} degree(s): {', '.join(sorted(people))}")
    
    @staticmethod
    def flight_scheduling():
        """
        Optimizes flight routes using Floyd-Warshall for all-pairs shortest paths.
        """
        print("\n" + "="*60)
        print("FLIGHT ROUTE OPTIMIZATION")
        print("="*60)
        
        # Flight network: city -> [(destination, cost_usd, duration_hours)]
        flights = {
            'New York': [('Chicago', 150, 2.5), ('Miami', 200, 3), ('Los Angeles', 350, 5.5)],
            'Chicago': [('New York', 150, 2.5), ('Denver', 180, 2), ('Dallas', 160, 2)],
            'Miami': [('New York', 200, 3), ('Dallas', 220, 2.5)],
            'Los Angeles': [('New York', 350, 5.5), ('Denver', 200, 2), ('Seattle', 180, 2.5)],
            'Denver': [('Chicago', 180, 2), ('Los Angeles', 200, 2), ('Seattle', 250, 2.5)],
            'Dallas': [('Chicago', 160, 2), ('Miami', 220, 2.5)],
            'Seattle': [('Los Angeles', 180, 2.5), ('Denver', 250, 2.5)]
        }
        
        # Create graph for Floyd-Warshall
        cities = list(set(flights.keys()) | {d for dests in flights.values() for d, _, _ in dests})
        n = len(cities)
        
        # Initialize distance matrix
        distances = {u: {v: float('infinity') for v in cities} for u in cities}
        next_city = {u: {v: None for v in cities} for u in cities}
        
        # Set direct flights
        for city in cities:
            distances[city][city] = 0
            if city in flights:
                for dest, cost, _ in flights[city]:
                    distances[city][dest] = cost
                    next_city[city][dest] = dest
        
        # Floyd-Warshall algorithm
        for k in cities:
            for i in cities:
                for j in cities:
                    if distances[i][k] + distances[k][j] < distances[i][j]:
                        distances[i][j] = distances[i][k] + distances[k][j]
                        next_city[i][j] = next_city[i][k]
        
        # Display results
        print("\nCheapest flight routes between all city pairs:")
        print("-" * 60)
        
        for origin in sorted(cities):
            for dest in sorted(cities):
                if origin != dest and distances[origin][dest] != float('infinity'):
                    # Reconstruct path
                    path = [origin]
                    current = origin
                    while current != dest:
                        current = next_city[current][dest]
                        path.append(current)
                    
                    print(f"{origin} → {dest}: ${distances[origin][dest]}")
                    if len(path) > 2:
                        print(f"  Route: {' → '.join(path)} (with connections)")
                    else:
                        print(f"  Route: Direct flight")


def main():
    """Run all real-world application examples."""
    app = RealWorldApplications()
    
    # Run all examples
    app.gps_navigation()
    app.network_routing()
    app.social_network_analysis()
    app.flight_scheduling()
    
    print("\n" + "="*60)
    print("SUMMARY: When to Use Each Algorithm")
    print("="*60)
    print("""
1. Dijkstra's Algorithm:
   - GPS navigation systems
   - Network routing (OSPF protocol)
   - Flight booking systems (positive costs)
   
2. Bellman-Ford Algorithm:
   - Currency exchange arbitrage detection
   - Network routing with variable conditions
   - Systems with negative edge weights
   
3. Floyd-Warshall Algorithm:
   - All-pairs shortest paths in small networks
   - Transitive closure computations
   - City-to-city distance matrices
   
4. A* Algorithm:
   - Video game pathfinding
   - Robotics navigation
   - Any domain with good heuristics
   
5. BFS (unweighted):
   - Social network analysis
   - Web crawling
   - Maze solving
    """)


if __name__ == "__main__":
    main()