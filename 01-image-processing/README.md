# Image Processing

Projeto desenvolvido como parte de uma iniciativa de estudos práticos em **Visão Computacional e Processamento de Imagens com Python**.

A aplicação consiste em uma ferramenta básica de processamento de imagens utilizando a biblioteca OpenCV. O desenvolvimento tem como objetivo explorar operações fundamentais de visão computacional, desde o carregamento e a análise de imagens até a aplicação de filtros e técnicas de detecção de bordas.

## Funcionalidades

- Carregamento e validação de imagens.
- Extração de informações dimensionais das imagens.
- Identificação de largura, altura e quantidade de canais.
- Conversão de imagens para escala de cinza.
- Aplicação de desfoque Gaussiano (*Gaussian Blur*).
- Detecção de bordas utilizando o algoritmo Canny.
- Salvamento das imagens processadas.
- Testes automatizados das principais funcionalidades.

## Tecnologias utilizadas

- Python
- OpenCV
- NumPy
- Pytest
- Git
- GitHub

## Estrutura do projeto

```text
01-image-processing/
│
├── src/
│   └── main.py
│
├── tests/
│   └── test_main.py
│
├── input/
│
├── output/
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Como executar

**1. Clone o repositório**

```bash
git clone URL_DO_REPOSITORIO
```

**2. Acesse a pasta do projeto**

```bash
cd computer-vision-lab/01-image-processing
```

**3. Crie e ative um ambiente virtual**

```bash
python -m venv .venv
```

No Windows:

```powershell
.venv\Scripts\Activate.ps1
```

**4. Instale as dependências**

```bash
pip install -r requirements.txt
```

**5. Adicione uma imagem**

Coloque uma imagem nos formatos JPG, JPEG ou PNG na pasta `input/`.

**6. Execute o processamento**

```bash
python src/main.py
```

As imagens processadas serão salvas automaticamente na pasta `output/`.

## Testes automatizados

O projeto utiliza a biblioteca `pytest` para verificar o funcionamento dos módulos e das principais operações de processamento de imagens.

Para executar os testes:

```bash
python -m pytest tests -v
```

**Resultado:** 9 testes automatizados aprovados.

## Conceitos aplicados

- Leitura e manipulação de imagens.
- Representação de imagens como matrizes de pixels.
- Espaços de cores e conversão para escala de cinza.
- Filtragem espacial.
- Suavização de imagens.
- Detecção de bordas.
- Manipulação de arquivos e diretórios com `pathlib`.
- Tratamento de exceções.
- Organização modular de código.
- Testes automatizados.

## Sobre o projeto

Este projeto faz parte de uma jornada de desenvolvimento prático em **Visão Computacional**, com foco na construção gradual de conhecimentos em processamento de imagens, Python e desenvolvimento de software.