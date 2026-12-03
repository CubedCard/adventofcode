line = 'roygbv' * 1000000

program = open("data.txt").read().strip()

total_travel = 0

for char in program:
    i = line.find(char)
    line = line[i+1:]
    total_travel += i+1

print(total_travel - 1)
