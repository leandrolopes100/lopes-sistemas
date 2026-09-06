from PIL import Image

LARGURA_MAXIMA = 1400


def reduzir_se_grande(caminho, largura_maxima=LARGURA_MAXIMA):
    with Image.open(caminho) as imagem:
        if imagem.width <= largura_maxima:
            return False
        altura = round(imagem.height * largura_maxima / imagem.width)
        reduzida = imagem.resize((largura_maxima, altura), Image.LANCZOS)
    reduzida.save(caminho, optimize=True)
    return True
