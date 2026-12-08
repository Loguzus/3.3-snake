from random import choice

SIZE = 30
START_LENGTH = 3


class Snake:
    def __init__(self):
        center = SIZE // 2
        self.body = [(center - i, center) for i in range(START_LENGTH)]
        self.direction = (1, 0)
        self.next_direction = self.direction
        self.alive = True
        self.food = self.new_food()

    @property
    def score(self):
        return len(self.body) - START_LENGTH

    def new_food(self):
        occupied = set(self.body)
        free = [(x, y) for y in range(SIZE) for x in range(SIZE)
                if (x, y) not in occupied]
        return choice(free) if free else None

    def turn(self, direction):
        dx, dy = self.direction
        if direction != (-dx, -dy):
            self.next_direction = direction

    def step(self):
        if not self.alive or self.food is None:
            return
        self.direction = self.next_direction
        dx, dy = self.direction
        x, y = self.body[0]
        head = (x + dx, y + dy)
        inside = 0 <= head[0] < SIZE and 0 <= head[1] < SIZE
        if not inside or head in self.body[:-1]:
            self.alive = False
            return
        self.body.insert(0, head)
        if head == self.food:
            self.food = self.new_food()
        else:
            self.body.pop()
