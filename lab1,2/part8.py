import math

lines = []
all_sums = []
file = open('file1', 'r')
for line in file:
    if line.startswith('ATOM'):
        lines.append(line)
file.close()

for i in range(len(lines)):
    total_distance_for_i = 0
    
    x1 = float(lines[i][30:38])
    y1 = float(lines[i][38:46])
    z1 = float(lines[i][46:54])

    for j in range(len(lines)):
        x2 = float(lines[j][30:38])
        y2 = float(lines[j][38:46])
        z2 = float(lines[j][46:54])
        dist = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
        total_distance_for_i += dist
        
    all_sums.append(total_distance_for_i)

min_val = min(all_sums)
min_index = all_sums.index(min_val)

output = open('file 12', 'w')
output.write("Central Atom\n")
output.write(lines[min_index])
output.close()
