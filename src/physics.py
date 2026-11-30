"""
Movement constants, shared by the game and the solver.

These two must agree. If the solver models different movement than the game
implements, it will certify levels the player cannot beat.
"""

TILE = 32

GRAVITY = 0.8
JUMP_SPEED = -16
PLAYER_SPEED = 5
MAX_FALL = 16
STOMP_BOUNCE = -13

PLAYER_W, PLAYER_H = 24, 48
ENEMY_W, ENEMY_H = 28, 28
ENEMY_SPEED = 1