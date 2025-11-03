import random

from pico2d import *

import game_framework
from state_machine import StateMachine

TIME_PER_ACTION = 0.5
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14

PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm
RUN_SPEED_KMPH = 20.0  # Km / Hour
RUN_SPEED_MPM = (RUN_SPEED_KMPH * 1000.0 / 60.0)
RUN_SPEED_MPS = (RUN_SPEED_MPM / 60.0)
RUN_SPEED_PPS = (RUN_SPEED_MPS * PIXEL_PER_METER)

class Idle:
    def __init__(self, bird):
        self.bird = bird
        pass

    def enter(self, event):
        pass

    def exit(self):
        pass

    def do(self):
        self.bird.frame = (self.bird.frame + FRAMES_PER_ACTION * game_framework.frame_time) % 14
        self.bird.x += self.bird.dir * RUN_SPEED_PPS * game_framework.frame_time
        pass

    def draw(self):
        self.bird.clip_composite_draw((self.bird.frame%5 - self.bird.frame/3)* 918/5, 506/3*(2-int(self.bird.frame%5)), 100, 100, 0, '', self.bird.x, self.bird.y, 100, 100)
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