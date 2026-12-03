map_p1 = []
with open("day03/input.txt", "r") as data:
    for line in data:
        map_p1.append(line.strip())
    data.close()

print(type(map_p1), map_p1[5][0]) #map[y][x]

def count_squares(map: list) -> int:
    corner_x = 0
    corner_y = 0
    squares = 0
    for y1 in range(len(map)):
        for x1 in range(len(map[0])):
            if map[y1][x1] == "#":
                corner_x = x1
                corner_y = y1
                for x2 in range(len(map[0])-corner_x):
                    if x2 > 0 and map[y1][x1 + x2] == "#":
                        if y1+x2 < len(map):
                            if map[y1+x2][x1] == "#" and map[y1+x2][x1+x2] == "#":
                                squares += 1
                        else: continue
                    else: continue
            else: continue
    return squares

print(count_squares(map_p1))

def count_rotated_squares(map: list) -> int:
    corner_x = 0
    corner_y = 0
    squares = 0
    for y1 in range(len(map)):
        for x1 in range(len(map[0])):
            if map[y1][x1] == "#":
                corner_x = x1
                corner_y = y1
                for x2 in range(len(map[0])-corner_x):
                    for y2 in range(len(map)-corner_y):
                        if x2 > 0 and y2 > 0 and 0 <= x1-y2 and map[y1+y2][x1+x2] == "#":
                            if 0 <= y1+x2+y2 < len(map) and 0 <= x1-y2+x2 < len(map[0]):
                                if map[y1+x2][x1-y2] == "#" and map[y1+x2+y2][x1-y2+x2] == "#":
                                    squares += 1
    return squares

print(count_rotated_squares(map_p1))
print("sum: ", 1012 + 309)