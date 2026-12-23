# file = open(r"examples\day3p1e3.txt", 'r')
file = open(r"inputs\day3.txt", 'r')
data = file.read().split('\n')
file.close()

height = len(data)
width = len(data[0])

ios = [] # initial-order squares

for row in range(height):
    for col in range(width-1):
        if data[row][col] == '#':
            ios.append((col, row))

count = 0
for coord in ios:
    fos = []
    col = coord[0]
    row = coord[1]
    for c in range(col+1, width):
        if data[row][c] == '#':
            fos.append(c)
    # print(fos)
    for x in fos:
        # print("row", x)
        for y in range(row+1, width):
            # print("col", y)
            if y-row == x-col and data[y][x] == '#' and data[y][col] == '#':
                # print("found", col, row)
                count += 1
print(count)