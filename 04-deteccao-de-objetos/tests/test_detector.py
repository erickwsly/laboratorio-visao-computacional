
from pathlib import Path

import numpy as np
import pytest

from src.detector import DetectorObjetos


def test_detector_carrega_modelo():
    detector = DetectorObjetos()

    assert detector.modelo is not None


def test_detector_seleciona_dispositivo():
    detector = DetectorObjetos()

    assert detector.dispositivo in (0, "cpu")


def test_detector_rejeita_imagem_inexistente():
    detector = DetectorObjetos()

    with pytest.raises(FileNotFoundError):
        detector.detectar("imagem_inexistente.jpg")


def test_detector_retorna_resultados():
    caminho_imagem = (
        Path(__file__).resolve().parent.parent
        / "input"
        / "imagem_teste.jpg"
    )

    detector = DetectorObjetos()
    resultados = detector.detectar(caminho_imagem)

    assert len(resultados) > 0
    assert resultados[0].boxes is not None


def test_detector_salva_resultado(tmp_path):
    detector = DetectorObjetos()

    imagem = np.zeros((100, 100, 3), dtype=np.uint8)
    resultado = detector.modelo.predict(
        source=imagem,
        device=detector.dispositivo,
        verbose=False
    )

    caminho_saida = tmp_path / "resultado.jpg"

    detector.salvar_resultado(resultado, caminho_saida)

    assert caminho_saida.exists()
    assert caminho_saida.stat().st_size > 0
