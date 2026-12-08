
from pathlib import Path

import cv2

from melhoria import (
    ajustar_brilho,
    ajustar_contraste,
    normalizar_imagem,
    equalizar_histograma,
    aplicar_clahe,
    salvar_imagem,
)


# Diretórios do projeto
PASTA_PROJETO = Path(__file__).resolve().parent.parent
PASTA_ENTRADA = PASTA_PROJETO / "input"
PASTA_SAIDA = PASTA_PROJETO / "output"

# Imagem utilizada
ARQUIVO_ENTRADA = PASTA_ENTRADA / "exercise.jpg"


def main():
    """Executa as técnicas de melhoria na imagem de entrada."""

    PASTA_SAIDA.mkdir(parents=True, exist_ok=True)

    imagem = cv2.imread(str(ARQUIVO_ENTRADA))

    if imagem is None:
        raise FileNotFoundError(
            f"Não foi possível carregar a imagem: {ARQUIVO_ENTRADA}"
        )

    resultados = {
        "brilho": ajustar_brilho(imagem, valor=40),
        "contraste": ajustar_contraste(imagem, fator=1.5),
        "normalizada": normalizar_imagem(imagem),
        "histograma": equalizar_histograma(imagem),
        "clahe": aplicar_clahe(imagem),
    }

    for nome, resultado in resultados.items():
        caminho_saida = PASTA_SAIDA / f"{nome}.jpg"
        salvar_imagem(str(caminho_saida), resultado)
        print(f"Imagem salva: {caminho_saida.name}")

    print("\nProcessamento concluído!")
    print(f"Total de imagens geradas: {len(resultados)}")


if __name__ == "__main__":
    main()
