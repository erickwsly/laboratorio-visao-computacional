
import cv2
import numpy as np
import pytest

from src.deteccao import (
    detectar_canny,
    detectar_sobel,
    detectar_laplaciano,
    detectar_caracteristicas_orb,
    salvar_imagem
)


@pytest.fixture
def imagem_teste():
    """
    Cria uma imagem sintética para os testes.
    """
    imagem = np.zeros((200, 200, 3), dtype=np.uint8)

    cv2.rectangle(
        imagem,
        (40, 40),
        (160, 160),
        (255, 255, 255),
        -1
    )

    cv2.circle(
        imagem,
        (100, 100),
        30,
        (0, 0, 0),
        -1
    )

    return imagem


def test_detectar_canny(imagem_teste):
    resultado = detectar_canny(imagem_teste)

    assert resultado.shape == (200, 200)
    assert resultado.dtype == np.uint8
    assert np.count_nonzero(resultado) > 0


def test_detectar_sobel(imagem_teste):
    resultado = detectar_sobel(imagem_teste)

    assert resultado.shape == (200, 200)
    assert resultado.dtype == np.uint8
    assert np.count_nonzero(resultado) > 0


def test_detectar_laplaciano(imagem_teste):
    resultado = detectar_laplaciano(imagem_teste)

    assert resultado.shape == (200, 200)
    assert resultado.dtype == np.uint8
    assert np.count_nonzero(resultado) > 0


def test_detectar_caracteristicas_orb(imagem_teste):
    resultado, quantidade = detectar_caracteristicas_orb(imagem_teste)

    assert resultado.shape == imagem_teste.shape
    assert resultado.dtype == np.uint8
    assert isinstance(quantidade, int)
    assert quantidade >= 0


def test_salvar_imagem(tmp_path, imagem_teste):
    caminho = str(tmp_path / "resultado.jpg")

    salvar_imagem(caminho, imagem_teste)

    imagem_salva = cv2.imread(caminho)

    assert imagem_salva is not None
    assert imagem_salva.shape == imagem_teste.shape


def test_salvar_imagem_caminho_invalido(imagem_teste):
    with pytest.raises(ValueError):
        salvar_imagem("caminho_inexistente/resultado.jpg", imagem_teste)
