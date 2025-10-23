import pygame as pg
from game.ball import Ball
from game.player import Player
from sys import exit
import cv2
from desafio import process_frame_for_scoring
from settings import *
class Game:
    def __init__(self):
        pg.init()
        
        self.__WIN_SIZE = self.__WIN_WIDTH, self.__WIN_HEIGHT = 800, 600
        self.__screen = pg.display.set_mode(self.__WIN_SIZE)
        pg.display.set_caption("PonGui")

        self.__screen_rect = pg.Rect((0, 0), self.__WIN_SIZE)
        self.__clock = pg.Clock()
        self.__running = False
        self.__dt = 0
        self.__keys = ()

        self.__start_mode = True
        self.__start_time = pg.time.get_ticks()

        self.__players = (Player(self, 1), Player(self, 2))
        self.__ball = Ball(self)

        self.__font = pg.font.SysFont("Arial", 50)
    @property
    def ball(self):
        return self.__ball
    @property
    def players(self):
        return self.__players
    @property
    def WIN_WIDTH(self):
        return self.__WIN_WIDTH

    @property
    def WIN_HEIGHT(self):
        return self.__WIN_HEIGHT

    @property
    def WIN_SIZE(self):
        return self.__WIN_SIZE

    @property
    def screen(self):
        return self.__screen

    @property
    def screen_rect(self):
        return self.__screen_rect

    @property
    def clock(self):
        return self.__clock

    @property
    def running(self):
        return self.__running


    @property
    def dt(self):
        return self.__dt



    @property
    def keys(self):
        return self.__keys

    @keys.setter
    def keys(self, value):
        if not isinstance(value, (tuple, list, pg.key.ScancodeWrapper)):
            raise TypeError("keys deve ser uma sequência de teclas.")
        self.__keys = value

    @property
    def font(self):
        return self.__font

    def get_y_coords(self, y):
        y_pygame = self.WIN_HEIGHT - y  
        return y_pygame

    def player_1_pontuou(self):
        self.__players[1].score += 1
        self.__restart()

    def player_2_pontuou(self):
        self.__players[0].score += 1
        self.__restart()
    def draw_bounding_rect(self,x,y,width,height,color=RED):
            pg.draw.rect(
            self.__screen,
            color,
            (x,y,width,height),
            width=2
        )
    def __process_scoring(self):
        
        frame_pixels = pg.surfarray.pixels3d(self.screen)
        frame_pixels = frame_pixels.transpose([1, 0, 2])
        frame_bgr = cv2.cvtColor(frame_pixels, cv2.COLOR_RGB2BGR)
        process_frame_for_scoring(frame_bgr,self)

    def __restart(self):
        self.__ball.rect.center = self.__ball.init_position
        self.__ball.set_direction()
        for p in self.__players:
            p.rect.center = p.init_pos

        self.__running = False
        self.__start_time = pg.time.get_ticks()
        self.__start_mode = True

    def __start(self):
        if not self.__start_mode:
            return
        current_time = pg.time.get_ticks()
        if (current_time - self.__start_time) >= 2000:
            self.__running = True
            self.__start_mode = False

    def __draw_score(self):
        score1_surf = self.font.render(str(self.players[0].score), True, "gray")
        score1_rect = score1_surf.get_rect(center=(self.WIN_WIDTH / 4, 50))

        score2_surf = self.font.render(str(self.players[1].score), True, "gray")
        score2_rect = score2_surf.get_rect(center=(self.WIN_WIDTH * 3 / 4, 50))
        
        self.screen.blit(score1_surf, score1_rect)
        self.screen.blit(score2_surf, score2_rect)

    def __draw(self):
        pg.draw.line(
            self.screen, (50, 50, 50), (self.WIN_WIDTH / 2, 0), (self.WIN_WIDTH / 2, self.WIN_HEIGHT), 5
        )
        pg.draw.circle(
            self.screen, (50, 50, 50), (self.WIN_WIDTH / 2, self.WIN_HEIGHT / 2), 25
        )
        self.__ball.draw()
        for p in self.__players:
            p.draw()
        self.__draw_score()

    def __update(self):
        if not self.running:
            return
        
        self.__ball.update()
        for p in self.__players:
            p.update()

    def run(self):
        while True:
            self.__dt = self.clock.tick(60) / 1000
            self.keys = pg.key.get_pressed()

            for e in pg.event.get():
                if e.type == pg.QUIT:
                    pg.quit()
                    exit()

            self.screen.fill("black")

            self.__start()
            self.__update()
            self.__draw()
            self.__process_scoring()
            pg.display.flip()
