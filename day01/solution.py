with open("day01/input.txt", "r") as data:
    id_list = [int(line.strip()) for line in data]

counter = {}
for i in id_list:
    if i in counter.keys():
        counter[i] += 1

    else:
        counter[i] = 1

sorted_counter = sorted(counter.items(), key = lambda kv:kv[1])
searched1 = sorted_counter[-3:]
ids1 = [id[0] for id in searched1]

solution1 = ids1[0] * ids1[1] * ids1[2]

print(f"Most common: {solution1}")

searched2 = sorted_counter[:3]
ids2 = [id[0] for id in searched2]

solution2 = ids2[0] * ids2[1] * ids2[2]

print(f"Least common: {solution2}")

