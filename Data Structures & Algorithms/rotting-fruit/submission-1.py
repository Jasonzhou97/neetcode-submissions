
def get_neighbours(r,c,grid):
    delta_r = [-1,0,1,0]
    delta_c = [0,1,0,-1]
    res = []
    for i in range(len(delta_r)):
        nextr = delta_r[i] + r
        nextc = delta_c[i] + c
        if 0<=nextr<len(grid) and 0<=nextc<len(grid[0]):
            res.append((nextr,nextc))

    return res

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        fresh = 0
        queue = deque([])
        # iterate through grid to get all rotten and healthy oranges
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    queue.append((i,j))
        time = 0

        if fresh == 0:
            return time

        
        while len(queue)!=0:
            for _ in range(len(queue)):
                i,j = queue.popleft()
                for nextr,nextc in get_neighbours(i,j,grid):
                    if grid[nextr][nextc] == 1:
                        fresh -= 1
                        grid[nextr][nextc] = 2
                        queue.append((nextr,nextc,))
            time += 1

        return time-1 if fresh==0 else -1

