import random

from pico2d import *

import game_framework
from state_machine import StateMachine

TIME_PER_ACTION = 0.5
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14

PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm
RUN_SPEED_KMPH = 40.0  # Km / Hour
RUN_SPEED_MPM = (RUN_SPEED_KMPH * 1000.0 / 60.0)
RUN_SPEED_MPS = (RUN_SPEED_MPM / 60.0)
RUN_SPEED_PPS = (RUN_SPEED_MPS * PIXEL_PER_METER)

class Idle:
    def __init__(self, bird):
        self.bird = bird

    def enter(self, event):
        pass

    def exit(self):
        pass

    def do(self):
        self.bird.frame = (self.bird.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 14
        self.bird.x += self.bird.dir * RUN_SPEED_PPS * game_framework.frame_time
        if self.bird.x > 1550:
            self.bird.dir = -1
        elif self.bird.x < 50:
            self.bird.dir = 1


    def draw(self):
        if self.bird.dir == 1:
            self.bird.image.clip_composite_draw(int(918/5)*int(self.bird.frame-5*(int(self.bird.frame//5))), int(506/3)*(2-int(self.bird.frame//5)), int(918/5), int(506/3), 0, '', self.bird.x, self.bird.y, 100, 100)
        elif self.bird.dir == -1:
            self.bird.image.clip_composite_draw(int(918/5)*int(self.bird.frame-5*(int(self.bird.frame//5))), int(506/3)*(2-int(self.bird.frame//5)), int(918/5), int(506/3), 0, 'h', self.bird.x, self.bird.y, 100, 100)

class Bird:
    image = None
    def __init__(self):
        self.x, self.y = random.randint(50, 1550), 500 + random.randint(-50, 50)
        self.frame = random.randint(0, 15)
        self.dir = -1 + random.randint(0, 1)*2
        if Bird.image == None:
            self.image = load_image('bird_animation.png')

        self.IDLE = Idle(self)
        self.state_machine = StateMachine(
            self.IDLE,
            {
                self.IDLE: {}
            }
        )
    def update(self):
        self.state_machine.update()


    def handle_event(self, event):
        pass

    def draw(self):
        self.state_machine.draw()
