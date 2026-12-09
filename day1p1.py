file = open(r"inputs\day1.txt")
data = [int(x) for x in file.read().split('\n')]
file.close()
common = dict()
for id in data:
    if id in common.keys():
        common[id] += 1
        continue
    common[id] = 1
to_sort = []
for id in common.keys():
    to_sort.append((id, common[id]))
mult = 1
for num in sorted(to_sort, key=lambda x : x[1], reverse=True)[:3]:
    mult *= num[0]
print(mult)