from pico2d import *
import random
import common
import game_world


class Ball:
    image = None
    def __init__(self):
        if Ball.image is None:
            Ball.image = load_image('ball21x21.png')
        self.x = random.randint(100, common.court.w - 100)
        self.y = random.randint(100, common.court.h - 100)

    def update(self):
        pass

    def draw(self):
        sx = self.x - common.court.window_left
        sy = self.y - common.court.window_bottom
        self.image.draw(sx, sy)
        draw_rectangle(*self.get_bb(), 0, 255, 0)

    def get_bb(self):
        sx = self.x - common.court.window_left
        sy = self.y - common.court.window_bottom
        return sx - 12, sy - 12, sx + 12, sy + 12

    def handle_collision(self, group, other):
        if group == 'boy:ball':
            print('공과 충돌')
            game_world.remove_object(self)