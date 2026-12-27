
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import math


def preparar_cenario(caminho, tamanho=(720, 720)):
    imagem = Image.open(caminho).convert("RGB")
    imagem = imagem.resize(tamanho)
    return imagem.convert("RGBA")


def criar_cenario(imagem, progresso):
    """
    Revela o campo de flores gradualmente,
    começando pela parte inferior da imagem.
    """

    escuro = Image.new("RGBA", imagem.size, (5, 5, 20, 255))

    # O céu aparece primeiro, enquanto o campo permanece escuro.
    base = Image.blend(escuro, imagem, 0.22)

    largura, altura = imagem.size
    mascara = Image.new("L", imagem.size, 0)
    pixels = mascara.load()

    limite = altura * (0.92 - progresso * 0.48)

    for y in range(int(altura * 0.48), altura):
        for x in range(largura):
            distancia = limite - y
            intensidade = max(0, min(255, int((distancia + 35) * 4)))
            pixels[x, y] = intensidade

    mascara = mascara.filter(ImageFilter.GaussianBlur(12))

    campo = Image.blend(base, imagem, 0.92)
    resultado = Image.composite(campo, base, mascara)

    return resultado


def adicionar_estrelas(imagem, tempo):
    camada = Image.new("RGBA", imagem.size, (0, 0, 0, 0))
    desenho = ImageDraw.Draw(camada)

    # Estrelas pequenas espalhadas pelo céu.
    for i in range(65):
        x = (i * 97 + 31) % imagem.width
        y = (i * 53 + 19) % 390

        brilho = int(100 + 100 * abs(math.sin(tempo * 0.12 + i)))
        raio = 1 if i % 3 else 2

        desenho.ellipse(
            (x-raio, y-raio, x+raio, y+raio),
            fill=(255, 240, 190, brilho)
        )

    return Image.alpha_composite(imagem, camada)


def adicionar_estrela_especial(imagem, tempo):
    camada = Image.new("RGBA", imagem.size, (0, 0, 0, 0))
    desenho = ImageDraw.Draw(camada)

    # Centro aproximado da estrela da imagem original.
    x, y = 358, 260

    pulsacao = (math.sin(tempo * 0.16) + 1) / 2
    raio = int(35 + pulsacao * 12)
    intensidade = int(100 + pulsacao * 100)

    # Halo luminoso.
    desenho.ellipse(
        (x-raio*2, y-raio*2, x+raio*2, y+raio*2),
        fill=(255, 210, 80, 45)
    )

    camada = camada.filter(ImageFilter.GaussianBlur(22))

    brilho = Image.new("RGBA", imagem.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(brilho)

    d.ellipse(
        (x-12, y-12, x+12, y+12),
        fill=(255, 255, 170, intensidade)
    )

    brilho = brilho.filter(ImageFilter.GaussianBlur(10))
    camada = Image.alpha_composite(camada, brilho)

    return Image.alpha_composite(imagem, camada)
