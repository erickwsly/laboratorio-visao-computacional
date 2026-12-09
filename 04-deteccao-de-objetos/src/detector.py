
from pathlib import Path

import torch
from ultralytics import YOLO


class DetectorObjetos:
    """Realiza detecção de objetos utilizando um modelo YOLO."""

    def __init__(self, modelo="yolo11n.pt"):
        self.dispositivo = 0 if torch.cuda.is_available() else "cpu"
        self.modelo = YOLO(modelo)

    def detectar(self, caminho_imagem):
        """Detecta objetos em uma imagem e retorna os resultados."""

        caminho_imagem = Path(caminho_imagem)

        if not caminho_imagem.exists():
            raise FileNotFoundError(
                f"Imagem não encontrada: {caminho_imagem}"
            )

        resultados = self.modelo.predict(
            source=str(caminho_imagem),
            device=self.dispositivo,
            save=False,
            verbose=False
        )

        return resultados

    def salvar_resultado(self, resultados, caminho_saida):
        """Salva a imagem com as caixas de detecção."""

        caminho_saida = Path(caminho_saida)
        caminho_saida.parent.mkdir(parents=True, exist_ok=True)

        imagem_processada = resultados[0].plot()

        from cv2 import imwrite

        sucesso = imwrite(str(caminho_saida), imagem_processada)

        if not sucesso:
            raise RuntimeError("Não foi possível salvar a imagem.")

        return caminho_saida
