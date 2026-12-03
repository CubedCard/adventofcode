nums = [int(line.strip()) for line in open("data.txt")]
d = { x: 0 for x in nums }

for num in nums:
    d[num] += 1

s = sorted(d.items(), key=lambda item: item[1], reverse=False) # True for part one

x = 1
l = 0

for i, v in s:
    if l == 3:
        break
    x = x * i
    print(x)
    l += 1

