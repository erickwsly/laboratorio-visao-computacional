# Melhoria de Imagens

Projeto desenvolvido com **Python, OpenCV e NumPy**, com o objetivo de estudar e aplicar técnicas de melhoria de imagens digitais.

A aplicação permite modificar características visuais de imagens, como brilho e contraste, além de aplicar técnicas de normalização e equalização de histograma.

## Funcionalidades

- Ajuste de brilho.
- Ajuste de contraste.
- Normalização de imagens.
- Equalização de histograma.
- Aplicação de CLAHE para melhoria do contraste local.
- Salvamento das imagens processadas.
- Testes automatizados com Pytest.

## Tecnologias utilizadas

- Python
- OpenCV
- NumPy
- Pytest

## Estrutura do projeto

```text
02-melhoria-de-imagens/
├── input/
│   └── exercise.jpg
├── output/
│   ├── brilho.jpg
│   ├── contraste.jpg
│   ├── normalizada.jpg
│   ├── histograma.jpg
│   └── clahe.jpg
├── src/
│   ├── melhoria.py
│   └── main.py
├── tests/
│   └── test_melhoria.py
├── requirements.txt
└── README.md
```

## Resultados

Abaixo estão os resultados obtidos com a aplicação das técnicas de melhoria de imagens.

### Imagem original

![Imagem original](input/exercise.jpg)

### Ajuste de brilho

![Imagem com brilho ajustado](output/brilho.jpg)

### Ajuste de contraste

![Imagem com contraste ajustado](output/contraste.jpg)

### Normalização

![Imagem normalizada](output/normalizada.jpg)

### Equalização de histograma

![Imagem com histograma equalizado](output/histograma.jpg)

### CLAHE

![Imagem processada com CLAHE](output/clahe.jpg)

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/erickwsly/laboratorio-visao-computacional.git
```

### 2. Entrar na pasta do projeto

```bash
cd laboratorio-visao-computacional/02-melhoria-de-imagens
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
python src/main.py
```

As imagens processadas serão salvas automaticamente na pasta `output`.

## Testes automatizados

Para executar os testes:

```bash
python -m pytest tests -v
```

Os testes verificam o funcionamento das técnicas de melhoria e o salvamento das imagens.

## Objetivo de aprendizagem

Este projeto foi desenvolvido para praticar conceitos fundamentais de Visão Computacional e processamento digital de imagens, utilizando bibliotecas amplamente empregadas no desenvolvimento de aplicações com Python.