import pygame as pg
from random import choice

class Ball:
    def __init__(self, game):
        self.game = game

        self.surf = pg.Surface((20, 20))
        self.surf.fill("white")
        self.init_position = (pg.Vector2(game.WIN_SIZE) / 2)
        self.rect = self.surf.get_frect(center=self.init_position)
        self.set_direction()
        self.speed = 200
    def set_direction(self):
        self.direction = pg.Vector2(choice([-1, 1]), choice([-1, 1]))

    def update(self):
        vel = self.direction * self.speed * self.game.dt
        self.rect.x += vel.x
        self.h_collide()
        self.rect.y += vel.y
        self.v_collide()

        if self.rect.top < 0:
            self.rect.top = 0
            self.direction.y *= -1
        elif self.rect.bottom > self.game.WIN_HEIGHT:
            self.rect.bottom = self.game.WIN_HEIGHT
            self.direction.y *= -1



        

    def h_collide(self):
        for player in self.game.players:
            if self.rect.colliderect(player.rect):
                if self.direction.x > 0:
                    self.direction.x *= -1
                    self.rect.right = player.rect.left
                elif self.direction.x < 0:
                    self.direction.x *= -1
                    self.rect.left = player.rect.right

    def v_collide(self):
        for player in self.game.players:
            if self.rect.colliderect(player.rect):
                if self.direction.y > 0:
                    self.direction.y *= -1
                    self.rect.bottom = player.rect.top
                elif self.direction.y < 0:
                    self.direction.y *= -1
                    self.rect.top = player.rect.bottom

    def draw(self):
        self.game.screen.blit(self.surf, self.rect)