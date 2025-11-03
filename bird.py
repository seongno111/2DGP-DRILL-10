import random

from pico2d import *
from state_machine import StateMachine

class Idle:
    def __init__(self, bird):
        self.bird = bird
        pass

    def enter(self, event):
        pass

    def exit(self):
        pass

    def do(self):
        pass

    def draw(self):
        self.bird.clip_composite_draw(self.bird.frame * 100, 0, 100, 100, 0, '', self.bird.x, self.bird.y, 100, 100)
        pass

class Bird:
    image = None
    def __init__(self):
        self.x, self.y = random.randint(50, 1550), 500 + random.randint(-50, 50)
        self.frame = random.randint(0, 15)
        self.face_dir = 1
        self.dir = 0
        if Bird.image == None:
            self.image = load_image('bird_animation_sheet.png')

        self.IDLE = Idle(self)
        self.state_machine = StateMachine(
            self.IDLE,
            {
                self.IDLE: {}
            }
        )