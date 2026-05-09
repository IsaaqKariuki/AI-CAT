"""
A* Search Algorithm Implementation
====================================
A* finds the OPTIMAL (shortest/cheapest) path from a start node to a goal node
in a weighted graph. It does this by always expanding the node with the lowest:

    f(n) = g(n) + h(n)

where:
    g(n) = actual cost from START to node n (what we've spent so far)
    h(n) = heuristic estimate from n to GOAL (our educated guess of remaining cost)

The heuristic must be ADMISSIBLE — it must never OVERESTIMATE the true cost.
This guarantee is what makes A* both OPTIMAL and COMPLETE.
"""

import heapq  # Python's built-in min-heap (priority queue) — always pops the smallest item


# ─────────────────────────────────────────────
# 1. Define the Graph (weighted, undirected)
# ─────────────────────────────────────────────
# Think of this as a road map. Each key is a city (node), and each value is a
# list of (neighbour, travel_cost) tuples — the roads connecting them.

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1), ('E', 3)],
    'D': [('B', 5), ('C', 1), ('E', 2), ('G', 3)],
    'E': [('C', 3), ('D', 2), ('G', 1)],
    'G': [('D', 3), ('E', 1)]   # G = Goal
}

# ─────────────────────────────────────────────
# 2. Defining  the Heuristic h(n)
# ─────────────────────────────────────────────
# These values are our "straight-line distance estimate" to the goal (G).
# In a real application (like GPS), this might be the Euclidean distance.
# Here we manually provide estimates. Notice they are all ≤ the true cost,
# which is the ADMISSIBILITY requirement that makes A* correct.

heuristic = {
    'A': 7,   # From A, we estimate 7 cost units to reach G
    'B': 6,
    'C': 4,
    'D': 2,
    'E': 1,
    'G': 0    # We're AT the goal — zero cost remaining
}


# ─────────────────────────────────────────────
# 3. The A* Function
# ─────────────────────────────────────────────

def astar(graph, heuristic, start, goal):
    """
    Runs A* search from 'start' to 'goal' on the given graph.

    Parameters:
        graph     : dict — adjacency list {node: [(neighbour, cost), ...]}
        heuristic : dict — estimated cost from each node to goal {node: h_value}
        start     : str  — the starting node
        goal      : str  — the destination node

    Returns:
        path : list of nodes from start to goal (inclusive)
        cost : total actual cost of the path
    """

    # ── Open List (Priority Queue) ──────────────────────────────────────────
    # The open list holds nodes that  we've DISCOVERED but not yet fully EXPLORED.
    # We use a min-heap so we always process the node with the lowest f(n) first.
    # Each item in the heap: (f_value, node, g_value, path_so_far)

    open_list = []
    start_f = heuristic[start]  # f(start) = g(start) + h(start) = 0 + h(start)
    heapq.heappush(open_list, (start_f, start, 0, [start]))
    #                           ^ f(n)   ^ node ^ g(n)  ^ path so far

    # ── Closed Set ──────────────────────────────────────────────────────────
    # Tracks nodes we've ALREADY FULLY EXPLORED so we don't revisit them.
    # Once a node is in the closed set, we've found its optimal path.
    closed_set = set()

    print(f"\n{'='*55}")
    print(f"  A* Search: {start} → {goal}")
    print(f"{'='*55}")

    # ── Main Loop ────────────────────────────────────────────────────────────
    while open_list:

        # Always pick the node with the LOWEST f(n) value
        f, current, g, path = heapq.heappop(open_list)

        print(f"\n  Exploring: '{current}'  |  g={g}  h={heuristic[current]}  f={f}")
        print(f"  Path so far: {' → '.join(path)}")

        # ── Goal Check ───────────────────────────────────────────────────────
        # Have we reached the goal? If so, we're done — A* guarantees this
        # is the optimal path because we always expand lowest-f first.
        if current == goal:
            print(f"\n{'='*55}")
            print(f"  GOAL REACHED!")
            print(f"  Optimal Path : {' → '.join(path)}")
            print(f"  Total Cost   : {g}")
            print(f"{'='*55}\n")
            return path, g

        # ── Skip if Already Explored ─────────────────────────────────────────
        # Because the heap can contain DUPLICATE entries for the same node
        # (added at different times with different g values), we skip a node
        # if we've already found its best route.
        if current in closed_set:
            print(f"  ⏭  '{current}' already explored — skipping.")
            continue

        # Mark current node as fully explored
        closed_set.add(current)

        # ── Expand Neighbours ────────────────────────────────────────────────
        for neighbour, edge_cost in graph[current]:

            if neighbour in closed_set:
                continue  # No point revisiting what we already know is optimal

            # Calculate this neighbour's g value: cost so far + cost of this edge
            new_g = g + edge_cost

            # Calculate f value for the neighbour
            new_f = new_g + heuristic[neighbour]

            # Record the path to this neighbour
            new_path = path + [neighbour]

            print(f"    → Neighbour '{neighbour}':  g={new_g}  h={heuristic[neighbour]}  f={new_f}")

            # Add to open list — the heap will ensure we explore lowest-f next
            heapq.heappush(open_list, (new_f, neighbour, new_g, new_path))

    # If we exhaust the open list without finding the goal, no path exists
    print("  No path found.")
    return None, float('inf')


# ─────────────────────────────────────────────
# 4. Run the Search
# ─────────────────────────────────────────────

if __name__ == "__main__":
    path, total_cost = astar(graph, heuristic, start='A', goal='G')

    if path:
        print(f"Summary:")
        print(f"  Path found : {' → '.join(path)}")
        print(f"  Total cost : {total_cost}")