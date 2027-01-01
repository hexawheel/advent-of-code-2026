# file = open(r"inputs\day6.txt", 'r')
file = open(r"examples\day6p1.txt", 'r')
data = file.read().split('\n')
file.close()
unique_ids = len(data)
square = 2
while square*square < unique_ids:
    square += 1
grid = []
for i in range(square):
    grid.append([])
    for i2 in range(square):
        grid[i].append(None)
print(grid)
dirs = ((0, 1), (1, 0), (0, -1), (-1, 0))
positions = {}
line_positions = {}
for l, line in enumerate(data):
    line_positions[line.split('-')[0]] = l
queue = [data[0].split('-')[0]]
visited = set()
first = True
while len(queue) > 0:
    this = queue[0]
    queue.pop(0)
    if this not in line_positions.keys():
        continue
    visited.add(this)
    line = data[line_positions[this]]
    connections = line.split('-')[1].split(',')
    if first:
        start_x = int(len(connections) > 2)
        start_y = int(len(connections) > 2)
        first = False
    else:
        start_x = positions[this][0]
        start_y = positions[this][1]
    grid[start_y][start_x] = this
    positions[this] = (start_x, start_y)
    offset = 0
    for i, dxdy in enumerate(dirs):
        index = i - offset
        if index == len(connections): break
        dx = dxdy[0]
        dy = dxdy[1]
        stdx = start_x+dx
        stdy = start_y+dy
        if stdx == square or stdy == square or grid[stdy][stdx] != None:
            offset += 1
            continue
        grid[stdy][stdx] = connections[index]
        positions[connections[index]] = (stdx, stdy)
        if connections[index] not in visited: queue.append(connections[index])
    print(grid)
    print(positions)
    print(queue)
    print(visited)