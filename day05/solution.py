def apnd(command, screen):
    if screen == 0:
        return command
    else: 
        str_screen = str(screen) 
        str_screen += str(command)
        return int(str_screen)

def times(command, screen):
    screen *= command
    return screen

def divide(command, screen):
    return screen//command

def replaces(command_a, command_b, screen):
    str_screen = str(screen)
    command_a_str = str(command_a)
    command_b_str = str(command_b)
    str_screen = str_screen.replace(command_a_str, command_b_str)
    return int(str_screen)

def octal(screen):
    octal = ""
    rest = 0
    zeroth = screen //4096 #0
    rest = screen % 4096 #123
    first = rest // 512 #0
    rest = rest % 512 #123
    second = rest // 64 #1
    rest = rest % 64 #59
    third = rest // 8 
    rest = rest % 8

    octal = str(zeroth) + str(first) + str(second) + str(third) + str(rest)
    octal = int(octal)

    return octal


def backspace(screen):
    str_screen = str(screen)
    if len(str_screen) == 1:
        return 0
    else:
        return int(str_screen[:-1])

def press(button, screen):
    dictionary = {"[*5]": times(5, screen), "[6]": apnd(6, screen), "[0->9]": replaces(0, 9, screen), "[/3]": divide(3, screen), "[1->9]": replaces(1, 9, screen), "[bksp]": backspace(screen), "[oct]": octal(screen), "[*6]": times(6, screen), "[7]": apnd(7, screen)}
    if len(str(dictionary[button])) <= 4:
        return dictionary[button]
    else: 
        return screen


def find_reachable(layout: list) -> list:
    reach = [[0]]
    i = 0
    while True:
        reach.append([0])
        for screen in reach[i]:
            for button in layout:
                number = press(button, screen)
                if number not in reach[i+1]:
                    reach[i+1].append(number)
        
        if len(reach[i+1]) == len(reach[i]):
            return reach[i+1]
        i += 1



if __name__ == "__main__":
    with open("day05/input.txt", "r") as data:
        s = data.read()
        buttons = s.split()

    print(buttons)
    print(sum(find_reachable(buttons)))
    