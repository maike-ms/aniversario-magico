
from PIL import Image
from efeitos import (
    preparar_cenario,
    criar_cenario,
    adicionar_estrelas,
    adicionar_estrela_especial
)
from textos import adicionar_texto, adicionar_mensagem_final

import os

# Configurações
LARGURA = 720
ALTURA = 720
FPS = 12
TOTAL_FRAMES = 120

# Carregar imagem original
imagem = preparar_cenario("assets/cenario.jpg")

quadros = []


def transicao(inicio, fim, frame):
    if frame < inicio:
        return 0

    if frame > fim:
        return 255

    return int(255 * (frame - inicio) / (fim - inicio))


print("Iniciando a criação da animação...")

for frame in range(TOTAL_FRAMES):

    # Progresso do nascimento das flores
    progresso = min(1, frame / 65)

    cena = criar_cenario(imagem, progresso)

    # Estrelas e homenagem à avó
    cena = adicionar_estrelas(cena, frame)
    cena = adicionar_estrela_especial(cena, frame)

    # Primeira frase
    if 12 <= frame <= 42:
        opacidade = transicao(12, 22, frame)
        cena = adicionar_texto(
            cena,
            "Qual sua magia favorita?",
            opacidade,
            55
        )

    # Segunda frase
    if 45 <= frame <= 82:
        opacidade = transicao(45, 55, frame)
        cena = adicionar_texto(
            cena,
            "A magia que faz florescer",
            opacidade,
            55
        )
        cena = adicionar_texto(
            cena,
            "um campo inteiro.",
            opacidade,
            95
        )

    # Mensagem de aniversário
    if frame >= 90:
        opacidade = transicao(90, 105, frame)

        cena = adicionar_mensagem_final(
            cena,
            opacidade
        )

    quadros.append(cena.convert("RGB"))

    if frame % 10 == 0:
        print(f"Processando: {frame}/{TOTAL_FRAMES}")

# Exportar GIF
os.makedirs("resultado", exist_ok=True)

quadros[0].save(
    "resultado/aniversario.gif",
    save_all=True,
    append_images=quadros[1:],
    duration=int(1000 / FPS),
    loop=0,
    optimize=True
)

print("Animação concluída!")
print("Arquivo: resultado/aniversario.gif")
