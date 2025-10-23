import pygame as pg

class Player:
    def __init__(self, game, num):
        self.game = game
        self.num = num

        self.init_pos = (50, game.WIN_HEIGHT / 2) if num == 1 else (game.WIN_WIDTH - 50, game.WIN_HEIGHT / 2)
        self.surf = pg.Surface((20, 80))
        self.surf.fill("white")
        self.rect = self.surf.get_frect(center=self.init_pos)
        self.speed = 400
        self.score = 0

        self.move_keys = {1: (pg.K_w, pg.K_s), 2: (pg.K_UP, pg.K_DOWN)}[num]

    def update(self):
        if self.game.keys[self.move_keys[0]]:
            self.rect.y -= self.speed * self.game.dt
        if self.game.keys[self.move_keys[1]]:
            self.rect.y += self.speed * self.game.dt
        self.rect.clamp_ip(self.game.screen_rect)


    def draw(self):
        self.game.screen.blit(self.surf, self.rect)