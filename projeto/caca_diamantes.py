"""
Projeto 2: Caça aos Diamantes
Autor: Jackson Roberio
Jogo 2D desenvolvido com Pygame Zero (pgzero).
"""

import random
import pgzrun

WIDTH = 640
HEIGHT = 480
TITLE = "Caça aos Diamantes"

jogador = Rect((300, 220), (36, 36))
velocidade = 5

diamante = Rect((120, 120), (26, 26))
lavas = [
    Rect((100, 350), (40, 40)),
    Rect((480, 100), (40, 40)),
    Rect((450, 340), (40, 40)),
]

pontos = 0
tempo_restante = 30.0
fim_de_jogo = False
mensagem_final = ""


def reposicionar_diamante():
    diamante.x = random.randint(30, WIDTH - 56)
    diamante.y = random.randint(60, HEIGHT - 56)


def reiniciar_jogo():
    global pontos, tempo_restante, fim_de_jogo, mensagem_final
    jogador.topleft = (300, 220)
    pontos = 0
    tempo_restante = 30.0
    fim_de_jogo = False
    mensagem_final = ""
    reposicionar_diamante()


def update(dt):
    global pontos, tempo_restante, fim_de_jogo, mensagem_final

    if fim_de_jogo:
        return

    tempo_restante -= dt
    if tempo_restante <= 0:
        tempo_restante = 0
        fim_de_jogo = True
        mensagem_final = f"Tempo esgotado! Pontuação final: {pontos}"
        return

    if keyboard.left and jogador.left > 0:
        jogador.x -= velocidade
    if keyboard.right and jogador.right < WIDTH:
        jogador.x += velocidade
    if keyboard.up and jogador.top > 50:
        jogador.y -= velocidade
    if keyboard.down and jogador.bottom < HEIGHT:
        jogador.y += velocidade

    if jogador.colliderect(diamante):
        pontos += 10
        reposicionar_diamante()

    for lava in lavas:
        if jogador.colliderect(lava):
            fim_de_jogo = True
            mensagem_final = f"Você encostou na lava! Pontuação: {pontos}"
            break


def draw():
    screen.fill((28, 32, 44))

    screen.draw.filled_rect(Rect((0, 0), (WIDTH, 45)), (18, 21, 30))
    screen.draw.text(f"Pontos: {pontos}", topleft=(15, 12), fontsize=28, color="white")
    screen.draw.text(
        f"Tempo: {int(tempo_restante)}s",
        topright=(WIDTH - 15, 12),
        fontsize=28,
        color="yellow",
    )

    for lava in lavas:
        screen.draw.filled_rect(lava, (220, 60, 50))
        screen.draw.rect(lava, (255, 150, 100))

    screen.draw.filled_rect(diamante, (0, 220, 255))
    screen.draw.filled_rect(jogador, (70, 200, 110))

    if fim_de_jogo:
        screen.draw.filled_rect(Rect((70, 170), (500, 140)), (15, 15, 25))
        screen.draw.rect(Rect((70, 170), (500, 140)), (255, 255, 255))
        screen.draw.text(
            mensagem_final, center=(WIDTH // 2, 215), fontsize=30, color="white"
        )
        screen.draw.text(
            "Pressione ESPAÇO para jogar novamente",
            center=(WIDTH // 2, 265),
            fontsize=24,
            color="cyan",
        )


def on_key_down(key):
    if fim_de_jogo and key == keys.SPACE:
        reiniciar_jogo()


pgzrun.go()
