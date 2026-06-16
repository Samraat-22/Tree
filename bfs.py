from collections import deque

def bfs(n, adjacent_list, starting_node):
    ans = []
    queue = deque()
    visited = {}
    
    queue.append(starting_node)
    visited[starting_node] = 1
    
    while len(queue) != 0:
        e = queue.popleft()
        ans.append(e)
        
        for node in adjacent_list[e]:
            if node not in visited:
                queue.append(node)
                visited[node] = 1
                
    return ans

A, B, C, D, E, F = 'A', 'B', 'C', 'D', 'E', 'F'
n = 6

adjacent_list = {
    A: [B, C],
    B: [D, E],
    C: [F],
    D: [],
    E: [],
    F: []
}

print(bfs(n, adjacent_list, A))