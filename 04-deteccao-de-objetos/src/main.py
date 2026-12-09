
from pathlib import Path

from detector import DetectorObjetos


PASTA_PROJETO = Path(__file__).resolve().parent.parent
PASTA_ENTRADA = PASTA_PROJETO / "input"
PASTA_SAIDA = PASTA_PROJETO / "output"

CAMINHO_IMAGEM = PASTA_ENTRADA / "imagem_teste.jpg"
CAMINHO_RESULTADO = PASTA_SAIDA / "resultado_deteccao.jpg"


def main():
    print("=== DETECÇÃO DE OBJETOS COM YOLO ===")

    detector = DetectorObjetos()

    print(f"Dispositivo utilizado: {detector.dispositivo}")
    print(f"Imagem de entrada: {CAMINHO_IMAGEM}")

    resultados = detector.detectar(CAMINHO_IMAGEM)

    print("\nObjetos identificados:")

    quantidade = 0

    for resultado in resultados:
        for caixa in resultado.boxes:
            classe_id = int(caixa.cls[0])
            confianca = float(caixa.conf[0])
            nome_classe = resultado.names[classe_id]

            quantidade += 1

            print(
                f"- {nome_classe}: "
                f"{confianca * 100:.2f}% de confiança"
            )

    print(f"\nTotal de objetos detectados: {quantidade}")

    detector.salvar_resultado(
        resultados,
        CAMINHO_RESULTADO
    )

    print(f"Imagem processada salva em: {CAMINHO_RESULTADO}")


if __name__ == "__main__":
    main()
