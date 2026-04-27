class Simulator:
    def __init__(self):
        self.position = {"X": 0.0, "Y": 0.0}
        self.path = []  # stores (start, end, command)

    def execute(self, command, coords):
        new_pos = self.position.copy()

        # Update only provided axes
        for axis in coords:
            new_pos[axis] = coords[axis]

        # 🚀 Avoid duplicate movement
        if new_pos != self.position:
            self.path.append((self.position.copy(), new_pos.copy(), command))

        # Update current position
        self.position = new_pos

    def run(self, commands):
        for command, coords in commands:
            self.execute(command, coords)
        return self.path