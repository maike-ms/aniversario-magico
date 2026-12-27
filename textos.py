
from PIL import Image, ImageDraw, ImageFont
import os


def carregar_fonte(tamanho):
    caminhos = [
        "DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    ]

    for caminho in caminhos:
        if os.path.exists(caminho):
            return ImageFont.truetype(caminho, tamanho)

    return ImageFont.load_default()


def adicionar_texto(imagem, frase, opacidade=255, y=65):
    camada = Image.new("RGBA", imagem.size, (0, 0, 0, 0))
    desenho = ImageDraw.Draw(camada)

    fonte = carregar_fonte(29)

    caixa = desenho.textbbox((0, 0), frase, font=fonte)
    largura = caixa[2] - caixa[0]

    x = (imagem.width - largura) // 2

    desenho.text(
        (x, y),
        frase,
        font=fonte,
        fill=(255, 239, 195, opacidade),
        stroke_width=1,
        stroke_fill=(60, 30, 70, opacidade)
    )

    return Image.alpha_composite(imagem, camada)


def adicionar_mensagem_final(imagem, opacidade=255):
    camada = Image.new("RGBA", imagem.size, (0, 0, 0, 0))
    desenho = ImageDraw.Draw(camada)

    fonte = carregar_fonte(31)
    frase = "Parabéns para mim!"

    caixa = desenho.textbbox((0, 0), frase, font=fonte)
    largura = caixa[2] - caixa[0]

    x = (imagem.width - largura) // 2

    desenho.text(
        (x, 70),
        frase,
        font=fonte,
        fill=(255, 230, 160, opacidade),
        stroke_width=2,
        stroke_fill=(70, 30, 80, opacidade)
    )

    return Image.alpha_composite(imagem, camada)
