import heapq
from collections import deque
import time


# load words
def load_dictionary(filename):
    with open(filename, 'r') as file:
        return set(w.strip().lower() for w in file if w.strip())


# get one-letter neighbors
def generate_neighbors(word, dictionary):
    neighbors = []
    for i in range(len(word)):
        for c in 'abcdefghijklmnopqrstuvwxyz':
            next_word = word[:i] + c + word[i+1:]
            if next_word in dictionary and next_word != word:
                neighbors.append(next_word)
    return neighbors


# bfs search
def bfs_word_ladder(start, end, dictionary, debug=False):
    if start == end:
        return [start]

    if start not in dictionary or end not in dictionary:
        if debug:
            print("Start or end not in dictionary.")
        return []

    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        current, path = queue.popleft()
        for neighbor in generate_neighbors(current, dictionary):
            if neighbor == end:
                return path + [end]
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    if debug:
        print("No path found.")
    return []


# heuristic for A*
def heuristic(a, b):
    return sum(x != y for x, y in zip(a, b))


# a* search
def a_star_word_ladder(start, end, dictionary, debug=False):
    if start == end:
        return [start]

    if start not in dictionary or end not in dictionary:
        if debug:
            print("Start or end not in dictionary.")
        return []

    open_list = []
    heapq.heappush(open_list, (heuristic(start, end), 0, start, [start]))
    visited = {start}

    while open_list:
        _, g, current, path = heapq.heappop(open_list)
        for neighbor in generate_neighbors(current, dictionary):
            if neighbor == end:
                return path + [end]
            if neighbor not in visited:
                visited.add(neighbor)
                f = g + 1 + heuristic(neighbor, end)
                heapq.heappush(open_list, (f, g + 1, neighbor, path + [neighbor]))

    if debug:
        print("No path found.")
    return []


# compare bfs and a*
def compare_algorithms(start, end, dictionary, debug=False):
    print(f"Start: {start}")
    print(f"End: {end}\n")

    if len(start) != len(end):
        print("Words must match length.")
        return

    print("Running BFS...")
    t0 = time.time()
    bfs_result = bfs_word_ladder(start, end, dictionary, debug)
    bfs_time = time.time() - t0

    if bfs_result:
        print("BFS Path:", " → ".join(bfs_result))
    else:
        print("No valid ladder found using BFS.")
    print(f"BFS Time: {bfs_time:.6f}s\n")

    print("Running A*...")
    t0 = time.time()
    a_star_result = a_star_word_ladder(start, end, dictionary, debug)
    a_star_time = time.time() - t0

    if a_star_result:
        print("A* Path:", " → ".join(a_star_result))
    else:
        print("No valid ladder found using A*.")
    print(f"A* Time: {a_star_time:.6f}s\n")


# run test
if __name__ == "__main__":
    dictionary = load_dictionary("dictionary.txt")
    compare_algorithms("plant", "plate", dictionary, debug=True)
   
