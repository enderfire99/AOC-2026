d = {}

with open("input.txt") as f:
  for x in f:
    if d.get(x) == None:
        d[x] = 1
    else:
        d[x] = d[x] + 1

sorted_d = sorted(d.items(), key=lambda item: item[1])

solution = int(sorted_d[-1][0]) * int(sorted_d[-2][0]) * int(sorted_d[-3][0])

print(solution)

