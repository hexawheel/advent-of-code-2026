# file = open(r"inputs\day9.txt")
file = open(r"examples\day9p1e1.txt")
data = [list(x) for x in file.read().split('\n')]
file.close()

width = len(data[0])
height = len(data)

def can_connect_left(x, y):
    if x <= 0: return False
    if data[y][x-1] in ('7', 'J', '#'): return False
    return True
def can_connect_right(x, y):
    if x >= width-1: return False
    if data[y][x+1] in ('F', 'L', '#'): return False
    return True
def can_connect_up(x, y):
    if y <= 0: return False
    if data[y-1][x] in ('L', 'J', '#'): return False
    return True
def can_connect_down(x, y):
    if y >= height-1: return False
    if data[y+1][x] in ('7', 'F', '#'): return False
    return True

if data[0][0] == '.':   data[0][0] = 'F'
if data[0][-1] == '.':  data[0][-1] = '7'
if data[-1][0] == '.':  data[-1][0] = 'L'
if data[-1][-1] == '.': data[-1][-1] = 'J'

for y in range(height):
    for x in range(width):
        if data[y][x] == '#':
            if can_connect_left(x-1, y):
                u = can_connect_up(x-1, y)
                d = can_connect_down(x-1, y)
                if u != d:
                    if u: data[y][x-1] = 'J'
                    elif d: data[y][x-1] = '7'
            if can_connect_right(x+1, y):
                u = can_connect_up(x+1, y)
                d = can_connect_down(x+1, y)
                if u != d:
                    if u: data[y][x+1] = 'L'
                    elif d: data[y][x+1] = 'F'

# for y in range(height):
#     for x in range(width-3):
#         triplet = data[y][x:x+3]
#         if triplet[1] == '.':
#             if triplet[0] != '.' and triplet[2] != '.':
#                 data[y][x+1] = '-'
has_updated = True # not true, but is needed to run while loop
while has_updated:
    has_updated = False
    for y in range(height):
        for x in range(width):
            if data[y][x] == '.':
                if (can_connect_left(x, y) and can_connect_right(x, y) and
                data[y][x-1] not in ('.', '#') and data[y][x+1] not in ('.', '#')):
                    data[y][x] = '-'; has_updated = True
                elif (can_connect_up(x, y) and can_connect_down(x, y) and
                    data[y-1][x] not in ('.', '#') and data[y+1][x] not in ('.', '#')):
                        data[y][x] = '|'; has_updated = True
                elif (can_connect_up(x, y) and can_connect_right(x, y) and
                    data[y-1][x] not in ('.', '#') and data[y][x+1] not in ('.', '#')):
                        data[y][x] = 'L'; has_updated = True
                elif (can_connect_up(x, y) and can_connect_left(x, y) and
                    data[y-1][x] not in ('.', '#') and data[y][x-1] not in ('.', '#')):
                        data[y][x] = 'J'; has_updated = True
                elif (can_connect_down(x, y) and can_connect_right(x, y) and
                    data[y+1][x] not in ('.', '#') and data[y][x+1] not in ('.', '#')):
                        data[y][x] = 'F'; has_updated = True
                elif (can_connect_down(x, y) and can_connect_left(x, y) and
                    data[y+1][x] not in ('.', '#') and data[y][x-1] not in ('.', '#')):
                        data[y][x] = '7'; has_updated = True
    for row in data:
        print(''.join(row))
    print()
    # if y > 0 and y < width-1 and data[y][0] == '.':
    #     if can_connect_up(0, y): data[y][0] = ''

microseconds = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}