# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None
#     def set_left(self, data):
#         self.left = Node(data)
#     def set_right(self, data):
#         self.right = Node(data)
#     def has_left(self): return self.left != None
#     def has_right(self): return self.right != None
#     def search_recursive(node, data, path):
#         if node.data == data:
#             path.append()

# class BTree:
#     def __init__(self, root):
#         self.root = Node(root)
#     def search(self, data):
#         path = []
#         self.root.search_recursive(self.root, data, path)
#         return path.reverse()

file = open(r"inputs\day7.txt")
# file = open(r"examples\day7p1.txt")
data = file.read().split('\n')
file.close()
data = [x.split(' ') for x in data]
instructions = {}
for d in data:
    instructions[d[0]] = d[2:]
mystery = {} # is between
to_know = {} # coord offsets
known = {}
to_solve = set() # checklist

queue = ["SHOVEL"]
while len(queue) > 0:
    this = queue[0]
    queue.pop(0)
    ins = instructions[this]
    if ins[0] == "between":
        queue.append(ins[1])
        queue.append(ins[3])
        mystery[this] = [ins[1], ins[3]]
        to_solve.add(this)
    elif ins[0] == "at":
        coord = [float(x) for x in ins[1].split(',')]
        known[this] = coord
    else: # is x,y from
        offset = ins[0]
        offset = offset.split(',')
        dx = offset[0]
        dy = offset[1]
        if dx[0] == '+': dx = int(dx[1:])
        else: dx = -int(dx[1:])
        if dy[0] == '+': dy = int(dy[1:])
        else: dy = -int(dy[1:])
        to_know[this] = [dx, dy, ins[2]]
        queue.append(ins[2])
        to_solve.add(this)
print(mystery)
print(to_know)
print(known)
print(to_solve)
while len(to_solve) > 1:
    print()
    to_remove = []
    for m in mystery:
        if m == "SHOVEL": continue
        solved = 0
        for i, coord in enumerate(mystery[m]):
            if type(coord) == str: # a label
                if coord in known:
                    mystery[m][i] = known[coord]
                    solved += 1
            elif type(coord) == list: # a known coord
                solved += 1
        if solved == 2:
            fc, sc = mystery[m][0], mystery[m][1] # first coord, second coord
            known[m] = [(fc[0]+sc[0])/2, (fc[1]+sc[1])/2]
            to_solve.remove(m)
            to_remove.append(m)
    for r in to_remove: mystery.pop(r)
    print(mystery)
    to_remove = []
    for tk in to_know:
        if tk == "SHOVEL": continue
        delta = to_know[tk]
        if delta[2] in known:
            kc = known[delta[2]]
            known[tk] = [kc[0]+delta[0], kc[1]+delta[1]]
            to_solve.remove(tk)
            to_remove.append(tk)
    for r in to_remove: to_know.pop(r)
    print(to_know)
    print(known)
    print(to_solve)
if "SHOVEL" in mystery:
    fid, sid = mystery["SHOVEL"][0], mystery["SHOVEL"][1]
    print(fid, sid)
    fc, sc = known[fid], known[sid]
    print(int((fc[0]+sc[0])/2), int((fc[1]+sc[1])/2), sep=',')
elif "SHOVEL" in to_know:
    delta = to_know["SHOVEL"]
    fc = known[delta[2]]
    dxdy = delta[:2]
    print(int(fc[0]+dxdy[0]), int(fc[1]+dxdy[1]), sep=',')
else:
    print("SHOVEL is neither an in-between or an is-from")
    exit()
