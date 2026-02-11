import os
import random
import string
import time

class FallingCharacterColumn:
    def __init__(self, x_pos: int, column_height: int, trail_height: int = 4):
        if trail_height >= column_height:
            print("Trail height cannot be larger or equal to column height!")
            return
        self.position = [x_pos, 0]
        self.column_height = column_height
        self.trail_height = trail_height
        # column generation
        self.column = random.choices(string.ascii_letters+string.digits+string.punctuation,k=column_height)
        self.update_trail()
    
    def update_trail(self):
        self.trail = self.column[self.position[1]:self.position[1]+self.trail_height]

    def update(self):
        self.position[1] += 1 # falling downwards buckooooooo
        self.update_trail()
    
    def get_position(self):
        return self.position
    
    def get_trail(self):
        return self.trail

class Matrix:
    falling_chars = []
    def __init__(self, size: tuple[int, int], trail_size: tuple[int, int]):
        if trail_size[0] < 1:
            print("Trail minimum height can't be less than 1!")
            return
        elif trail_size[1] > size[1]:
            print("trail height can't be bigger than board size!")
            return
        self.size = size

    def add_char(self, x_pos: int):
        falling_char = FallingCharacterColumn(
            x_pos=x_pos,
            column_height=size[1],
            trail_height=random.randint(1)
        )
        self.falling_chars.append(falling_char)
    
    def update(self):
        for falling_char in self.falling_chars:
            falling_char.update()
    
    def render_board(self):
        board = [[" " for _ in range(self.size[1])] for _ in range(self.size[0])]
        for falling_char in self.falling_chars: # why did i do it like this?
            pos = falling_char.get_position()
            
    


def main():
    size = (10,10)
    chars = 10
    while True:
        starting_time = time.time_ns()



        time_elapsed = (time.time_ns() - starting_time) * 1_000_000_000 # 1,000,000,000 nanoseconds to a second
        time.sleep(1/30-time_elapsed) # perfect 30fps

if __name__ == "__main__":
    main()