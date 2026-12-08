
import cv2
import numpy as np


def ajustar_brilho(imagem, valor=30):
    """Ajusta o brilho da imagem."""
    return cv2.convertScaleAbs(imagem, alpha=1.0, beta=valor)


def ajustar_contraste(imagem, fator=1.5):
    """Ajusta o contraste da imagem."""
    return cv2.convertScaleAbs(imagem, alpha=fator, beta=0)


def normalizar_imagem(imagem):
    """Normaliza os valores dos pixels entre 0 e 255."""
    return cv2.normalize(
        imagem,
        None,
        alpha=0,
        beta=255,
        norm_type=cv2.NORM_MINMAX
    )


def equalizar_histograma(imagem):
    """Aplica equalização de histograma em uma imagem em escala de cinza."""
    if len(imagem.shape) == 3:
        imagem = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

    return cv2.equalizeHist(imagem)


def aplicar_clahe(imagem):
    """Aplica CLAHE para melhorar o contraste local."""
    if len(imagem.shape) == 3:
        imagem = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    return clahe.apply(imagem)


def salvar_imagem(caminho, imagem):
    """Salva uma imagem no caminho informado."""
    sucesso = cv2.imwrite(caminho, imagem)

    if not sucesso:
        raise IOError(f"Não foi possível salvar a imagem: {caminho}")

    return True
