
from pathlib import Path

import cv2

from src.deteccao import (
    detectar_canny,
    detectar_sobel,
    detectar_laplaciano,
    detectar_caracteristicas_orb,
    salvar_imagem
)


DIRETORIO_PROJETO = Path(__file__).resolve().parent.parent
CAMINHO_ENTRADA = DIRETORIO_PROJETO / "input" / "exercise.jpg"
DIRETORIO_SAIDA = DIRETORIO_PROJETO / "output"


def main():
    DIRETORIO_SAIDA.mkdir(parents=True, exist_ok=True)

    imagem = cv2.imread(str(CAMINHO_ENTRADA))

    if imagem is None:
        raise FileNotFoundError(
            f"Não foi possível carregar a imagem: {CAMINHO_ENTRADA}"
        )

    resultados = {
        "canny.jpg": detectar_canny(imagem),
        "sobel.jpg": detectar_sobel(imagem),
        "laplaciano.jpg": detectar_laplaciano(imagem),
    }

    imagem_orb, quantidade = detectar_caracteristicas_orb(imagem)
    resultados["orb.jpg"] = imagem_orb

    for nome_arquivo, resultado in resultados.items():
        caminho = DIRETORIO_SAIDA / nome_arquivo
        salvar_imagem(str(caminho), resultado)
        print(f"Imagem salva: {caminho.name}")

    print(f"\nQuantidade de pontos de interesse ORB: {quantidade}")
    print("\nProcessamento concluído com sucesso!")


if __name__ == "__main__":
    main()
