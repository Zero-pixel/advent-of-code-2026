with open("day02/input.txt", "r") as data:
    path_sol = data.read()

def get_distance(path: str) -> int:
    order = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
    current = "r"
    distance = 0

    for colour in path:
        if colour == current:
            distance += 6
        else: 
            pos_curr = order[current]
            pos_next = order[colour]
            if pos_curr > pos_next:
                pos_next += 6
            distance += pos_next-pos_curr
            current = colour

    return distance

def rearrange(path: str) -> str:
    best_order = {"r": 1, "v": 2, "b": 3, "g": 4, "y": 5, "o": 6}
    counter = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    rearranged_path = ""
    for colour in path:
        counter[colour] += 1

    for colour in best_order.keys():
        for amount in range(counter[colour]):
            rearranged_path += str(colour)
    
    return rearranged_path





print(get_distance(path_sol))
print(get_distance(rearrange(path_sol)))