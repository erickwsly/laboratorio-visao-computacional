# Detecção de Objetos

Projeto desenvolvido com **Python, Ultralytics YOLO, OpenCV, NumPy e PyTorch**, com o objetivo de estudar e aplicar técnicas de detecção de objetos utilizando Inteligência Artificial.

A aplicação utiliza um modelo YOLO pré-treinado para identificar e classificar objetos em imagens, localizar suas posições e gerar imagens com caixas delimitadoras (*bounding boxes*).

## Funcionalidades

- Detecção de objetos utilizando YOLO11 Nano.
- Identificação e classificação de objetos em imagens.
- Estimativa de confiança das detecções.
- Localização dos objetos por meio de caixas delimitadoras.
- Utilização de GPU NVIDIA com CUDA para acelerar a inferência.
- Salvamento automático das imagens processadas.
- Testes automatizados com Pytest.

## Tecnologias utilizadas

- Python 3.12
- Ultralytics YOLO
- OpenCV
- NumPy
- PyTorch
- CUDA
- Pytest

## Estrutura do projeto

```text
04-deteccao-de-objetos/
│
├── input/
│   └── imagem_teste.jpg
│
├── output/
│   └── resultado_deteccao.jpg
│
├── src/
│   ├── detector.py
│   └── main.py
│
├── tests/
│   └── test_detector.py
│
├── requirements.txt
└── README.md
```

## Resultados

Abaixo estão os resultados obtidos durante a execução do modelo de detecção de objetos.

### Imagem original

![Imagem original](input/imagem_teste.jpg)

### Imagem com objetos detectados

![Resultado da detecção](output/resultado_deteccao.jpg)

Durante o teste, o modelo identificou cinco objetos na imagem: um ônibus e quatro pessoas.

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/erickwsly/laboratorio-visao-computacional.git
```

### 2. Entrar na pasta do projeto

```bash
cd laboratorio-visao-computacional/04-deteccao-de-objetos
```

### 3. Criar um ambiente virtual

```bash
python -m venv .venv
```

### 4. Instalar as dependências

```bash
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

**Observação:** para utilizar aceleração por GPU NVIDIA, é necessário instalar uma versão do PyTorch compatível com CUDA e com o driver da placa de vídeo.

O modelo YOLO11 Nano será baixado automaticamente pelo Ultralytics na primeira execução, caso não esteja disponível localmente.

### 5. Executar a aplicação

```bash
python src/main.py
```

As imagens processadas serão salvas automaticamente na pasta `output`.

## Testes automatizados

Para executar os testes:

```bash
python -m pytest tests -v
```

Os testes verificam o carregamento do modelo, a seleção do dispositivo de processamento, o tratamento de imagens inexistentes, a execução da detecção e o salvamento dos resultados.

## Objetivo de aprendizagem

Este projeto foi desenvolvido para praticar conceitos de Visão Computacional e Inteligência Artificial, explorando modelos de detecção de objetos, inferência com redes neurais e aceleração por GPU, utilizando bibliotecas amplamente empregadas no desenvolvimento de aplicações com Python.