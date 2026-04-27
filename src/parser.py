def parse_line(line):
    parts = line.strip().split()
    command = parts[0]

    coords = {}
    for part in parts[1:]:
        axis = part[0]
        value = float(part[1:])
        coords[axis] = value

    return command, coords


def parse_file(filepath):
    commands = []
    with open(filepath, "r") as file:
        for line in file:
            if line.strip():
                commands.append(parse_line(line))
    return commands