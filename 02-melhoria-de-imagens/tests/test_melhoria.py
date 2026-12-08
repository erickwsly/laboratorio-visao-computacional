
import numpy as np
import pytest

from src.melhoria import (
    ajustar_brilho,
    ajustar_contraste,
    normalizar_imagem,
    equalizar_histograma,
    aplicar_clahe,
    salvar_imagem,
)


@pytest.fixture
def imagem_teste():
    return np.array(
        [
            [[50, 80, 100], [100, 120, 150]],
            [[150, 160, 180], [200, 210, 220]],
        ],
        dtype=np.uint8,
    )


def test_ajustar_brilho(imagem_teste):
    resultado = ajustar_brilho(imagem_teste, valor=30)

    assert resultado.shape == imagem_teste.shape
    assert resultado.dtype == np.uint8
    assert resultado[0, 0, 0] == 80


def test_ajustar_contraste(imagem_teste):
    resultado = ajustar_contraste(imagem_teste, fator=1.5)

    assert resultado.shape == imagem_teste.shape
    assert resultado.dtype == np.uint8
    assert resultado[0, 0, 0] == 75


def test_normalizar_imagem(imagem_teste):
    resultado = normalizar_imagem(imagem_teste)

    assert resultado.shape == imagem_teste.shape
    assert resultado.dtype == np.uint8
    assert resultado.min() == 0
    assert resultado.max() == 255


def test_equalizar_histograma(imagem_teste):
    resultado = equalizar_histograma(imagem_teste)

    assert len(resultado.shape) == 2
    assert resultado.dtype == np.uint8


def test_aplicar_clahe(imagem_teste):
    resultado = aplicar_clahe(imagem_teste)

    assert len(resultado.shape) == 2
    assert resultado.dtype == np.uint8


def test_salvar_imagem(tmp_path, imagem_teste):
    caminho = str(tmp_path / "imagem_teste.png")

    resultado = salvar_imagem(caminho, imagem_teste)

    assert resultado is True

    import cv2
    imagem_salva = cv2.imread(caminho)

    assert imagem_salva is not None
    assert imagem_salva.shape == imagem_teste.shape
