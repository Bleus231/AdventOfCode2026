#DAY 1
from collections import defaultdict

freq = defaultdict(int)
line = input()


while line:
    line = input()
    if line:
        num = int(line)
        freq[num] += 1

sorted_dict = sorted(freq.items(), key=lambda item: item[1], reverse=True)
print(sorted_dict[::-1][:3])
res = 1
for x,y in sorted_dict[::-1][:3]:
     res *= x

print(res)
