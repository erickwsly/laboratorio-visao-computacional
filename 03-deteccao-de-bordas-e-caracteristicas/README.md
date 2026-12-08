# Detecção de Bordas e Características

Projeto desenvolvido com **Python, OpenCV e NumPy**, com o objetivo de estudar e aplicar técnicas de detecção de bordas e identificação de características em imagens digitais.

A aplicação permite identificar contornos, calcular gradientes e detectar pontos de interesse em imagens, utilizando diferentes algoritmos de Visão Computacional.

## Funcionalidades

- Detecção de bordas com Canny.
- Detecção de gradientes com Sobel.
- Detecção de bordas com o operador Laplaciano.
- Identificação de pontos de interesse com ORB.
- Salvamento das imagens processadas.
- Testes automatizados com Pytest.

## Tecnologias utilizadas

- Python
- OpenCV
- NumPy
- Pytest

## Estrutura do projeto

```text
03-deteccao-de-bordas-e-caracteristicas/
├── input/
│   └── exercise.jpg
├── output/
│   ├── canny.jpg
│   ├── sobel.jpg
│   ├── laplaciano.jpg
│   └── orb.jpg
├── src/
│   ├── deteccao.py
│   └── main.py
├── tests/
│   └── test_deteccao.py
├── requirements.txt
└── README.md
```

## Resultados

Abaixo estão os resultados obtidos com a aplicação das técnicas de detecção de bordas e características.

### Imagem original

![Imagem original](input/exercise.jpg)

### Detecção Canny

![Imagem processada com Canny](output/canny.jpg)

### Detecção Sobel

![Imagem processada com Sobel](output/sobel.jpg)

### Operador Laplaciano

![Imagem processada com Laplaciano](output/laplaciano.jpg)

### Detecção ORB

![Imagem com pontos de interesse identificados](output/orb.jpg)

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/erickwsly/laboratorio-visao-computacional.git
```

### 2. Entrar na pasta do projeto

```bash
cd laboratorio-visao-computacional/03-deteccao-de-bordas-e-caracteristicas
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

### 5. Executar a aplicação

```bash
python -m src.main
```

As imagens processadas serão salvas automaticamente na pasta `output`.

## Testes automatizados

Para executar os testes:

```bash
python -m pytest tests -v
```

Os testes verificam o funcionamento das técnicas de detecção, o formato das imagens geradas e o salvamento dos arquivos.

## Objetivo de aprendizagem

Este projeto foi desenvolvido para praticar conceitos fundamentais de Visão Computacional e processamento digital de imagens, explorando algoritmos de detecção de bordas, gradientes e características locais com bibliotecas amplamente utilizadas no desenvolvimento de aplicações com Python.