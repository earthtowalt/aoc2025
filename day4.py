with open('day4.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines() if line]

import numpy as np

grid = np.array([[int(char == '@') for char in line] for line in lines])
grid = np.pad(grid, 1)
#print(grid)

#grid[0] = grid[-2]
#grid[-1] = grid[1]
#grid[:, 0] = grid[:, -2]
#grid[:, -1] = grid[:, 1]
#print(grid)


mask = np.ones((3, 3), dtype=int)
mask[1][1] = 0

last_roll_count = -1
roll_count = grid.sum()
removed = 0

while last_roll_count != roll_count:
    

    reached = []
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[0]) - 1):
            surrounding_bales = mask * grid[i-1:i+2,j-1:j+2]
            s = surrounding_bales.sum()
            if s < 4 and grid[i,j]:
                reached.append((i, j))


    for i,j in reached:
        grid[i,j] = 0

    removed += len(reached)

    last_roll_count = roll_count
    roll_count = grid.sum()

print(removed)

#print(grid)

