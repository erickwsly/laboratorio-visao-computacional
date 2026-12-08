
import cv2
import numpy as np


def detectar_canny(imagem, limite_inferior=100, limite_superior=200):
    """
    Detecta bordas utilizando o algoritmo Canny.
    """
    escala_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    suavizada = cv2.GaussianBlur(escala_cinza, (5, 5), 0)

    bordas = cv2.Canny(
        suavizada,
        limite_inferior,
        limite_superior
    )

    return bordas


def detectar_sobel(imagem):
    """
    Detecta variações de intensidade utilizando os gradientes Sobel.
    """
    escala_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

    gradiente_x = cv2.Sobel(
        escala_cinza,
        cv2.CV_64F,
        1,
        0,
        ksize=3
    )

    gradiente_y = cv2.Sobel(
        escala_cinza,
        cv2.CV_64F,
        0,
        1,
        ksize=3
    )

    magnitude = cv2.magnitude(gradiente_x, gradiente_y)
    resultado = cv2.convertScaleAbs(magnitude)

    return resultado


def detectar_laplaciano(imagem):
    """
    Detecta bordas utilizando o operador Laplaciano.
    """
    escala_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

    laplaciano = cv2.Laplacian(
        escala_cinza,
        cv2.CV_64F
    )

    resultado = cv2.convertScaleAbs(laplaciano)

    return resultado


def detectar_caracteristicas_orb(imagem):
    """
    Detecta pontos de interesse utilizando o algoritmo ORB.
    """
    detector = cv2.ORB_create()

    escala_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

    pontos, descritores = detector.detectAndCompute(
        escala_cinza,
        None
    )

    resultado = cv2.drawKeypoints(
        imagem,
        pontos,
        None,
        color=(0, 255, 0),
        flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
    )

    quantidade = len(pontos)

    return resultado, quantidade


def salvar_imagem(caminho, imagem):
    """
    Salva uma imagem no caminho informado.
    """
    sucesso = cv2.imwrite(caminho, imagem)

    if not sucesso:
        raise ValueError(f"Não foi possível salvar a imagem: {caminho}")
