class Grid:
    def __init__(self, width, height, obstacles, start, goal):
        """
        width, height : grid dimensions
        obstacles     : set of (x, y)
        start         : (x, y)
        goal          : (x, y)
        """
        self.width = width
        self.height = height
        self.obstacles = set(obstacles)
        self.start = start
        self.goal = goal

    def in_bounds(self, state):
        x, y = state
        return 0 <= x < self.height and 0 <= y < self.width

    def passable(self, state):
        return state not in self.obstacles

    def is_valid(self, state):
        return self.in_bounds(state) and self.passable(state)

    def neighbors(self, state):
        x, y = state
        candidates = [
            (x - 1, y),  # up
            (x + 1, y),  # down
            (x, y - 1),  # left
            (x, y + 1),  # right
        ]

        result = []
        for next_state in candidates:
            if self.is_valid(next_state):
                result.append(next_state)

        return result
