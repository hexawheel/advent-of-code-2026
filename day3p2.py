from copy import deepcopy

# file = open(r"examples\day3p2e3.txt", 'r')
file = open(r"inputs\day3.txt", 'r')
data = file.read().split('\n')
file.close()

height = len(data)
width = len(data[0])

count = 0
corners = []
for y in range(height):
    for x in range(width-1):
        for sl in range(1, min(width-x, height-y)): # side length
            corners.append([[x, y], [x, y+sl], [x+sl, y], [x+sl, y+sl]])
            #               +0 +1   +1 +0      -1    +0   +0    -1

for corner in corners:
    pc = deepcopy(corner)
    for _ in range(corner[2][0]-corner[0][0]): # how much to shift the corners by
        is_square = [data[pos[1]][pos[0]] == '#' for pos in pc]
        s = sum(is_square)
        if s == 4:
            count += 1
        pc[0][1] += 1
        pc[1][0] += 1
        pc[2][0] -= 1
        pc[3][1] -= 1
print(count)