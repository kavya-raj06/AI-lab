import random

rows = 4
cols = 4
room = [[random.randint(0, 1) for _ in range(cols)] for _ in range(rows)]
class Vacuum:
    def __init__(self, room):
        self.room = room
        self.row = 0
        self.col = 0
    def clean(self):
        for i in range(len(self.room)):
            for j in range(len(self.room[i])):
                self.row = i
                self.col = j
                if self.room[i][j] == 1:
                    self.room[i][j] = 0
    def show_room(self):
        for row in self.room:
            print(row)
print("Initial state:")
for row in room:
    print(row)

vacuum = Vacuum(room)
vacuum.clean()

print("\nFinal state:")
vacuum.show_room()
