barcodes = []
long_barcode = ""
with open("day04/input.txt", "r") as data:
    for line in data:
        barcodes.append(line.strip())
        long_barcode += line.strip()
#print(barcodes)



def shortest_sequence(barcodes: list) -> int:
    counter = 0
    for barcode in barcodes:
        done = False
        for index in range(len(barcode)):
            if done == True:
                break 
            instruction = [None] * (index + 1)
            for position in range(len(barcode)):
                if barcode[position] == "?":
                    if position == len(barcode)-1:
                        counter += len(instruction)
                        done = True
                    else:
                        continue 
                elif barcode[position] == instruction[position%len(instruction)] or instruction[position%len(instruction)] is None:
                    instruction[position%len(instruction)] = barcode[position]
                    if position == len(barcode)-1:
                        counter += len(instruction)
                        done = True
                else:
                    break

    return counter


def shortest_sequence_2(barcode: str) -> int:
        for index in range(len(barcode)):
            instruction = [None] * (index + 1)
            for position in range(len(barcode)):
                if barcode[position] == "?":
                    if position == len(barcode)-1:
                        return len(instruction)
                    else:
                        continue 
                elif barcode[position] == instruction[position%len(instruction)] or instruction[position%len(instruction)] is None:
                    instruction[position%len(instruction)] = barcode[position]
                    if position == len(barcode)-1:
                        return len(instruction)
                else:
                    break



print(shortest_sequence(barcodes))
print(shortest_sequence_2(long_barcode))