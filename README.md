# Estudo do efeito da velocidade na aquisição de imagens em sistema de baixo custo

<img src="https://ismrquerytool.fct.unesp.br/assets/logoUnesp-DnApevcw.png" alt="Logo Unesp" width="375">

Desenvolvido por Davi Radighieri Martins, sob orientação de José de Souza Rodrigues e Kátia Lívia Zambon

---

## 1. Introdução

Este projeto faz parte de uma pesquisa maior que busca desenvolver soluções de baixo custo utilizando Inteligência Artificial (IA) para reconhecer gotas em processos de pulverização agrícola.

A finalidade desta parte é testar o efeito da velocidade na aquisição e tratamento de imagem com tecnologia barata para encontrar um ponto de ótimo da qualidade final do tratamento de imagem por IA.

## 2. Objetivos

Avaliar como a velocidade de movimentação da câmera influencia a captura e a qualidade das imagens, buscando encontrar uma condição adequada para seu processamento por Inteligência Artificial.

Para isso, o projeto envolve:
- Estudar o funcionamento da câmera e do sistema de captura;
- Realizar testes com diferentes velocidades;
- Analisar a qualidade das imagens obtidas;
- Coletar e processar os dados dos experimentos.

## 3. Tecnologias utilizadas

- **Python:** linguagem utilizada no desenvolvimento do programa.
- **OpenCV:** biblioteca responsável pela captura e manipulação de imagens.
- **CSV:** formato utilizado para armazenar os dados obtidos durante os testes.
- **PyInstaller:** ferramenta utilizada para gerar um executável do programa.

## 4. Funcionalidades

- Captura de vídeo por meio do aplicativo IP Webcam.
- Calculo de fps instantâneo e médio.
- Medição de intervalo entre frames.
- Armazenamento dos dados obtidos para CSV.

## 5. Instalação e execução

### Compatibilidade

O projeto é compatível apenas com Windows.

### Requisitos

- Python instalado;
- Pip (gerenciador de pacotes do Python);
- Um dispositivo que forneça uma fonte de vídeo pela rede (preferêncialmente pelo app "IP Webcam").

### Compilando

Para gerar/atualizar o executável (após alteração do código-fonte), utilize:

```bash
python -m PyInstaller --clean --onefile --collect-all cv2 --distpath . captura.py
```

### Instalação das dependências

1. Instale Python utilizando (recomenda-se 3.14+):

https://www.python.org/downloads/

2. Instale o OpenCV utilizando:

```bash
python -m pip install opencv-python
```

### Execução

No início da execução, será solicitado o endereço de fornecido pelo app IP Webcam.

Utilize o formato: 

`xxx.xxx.xx.xxx:xxxx`.

Em seguida, informe como deseja visualizar os dados:
- `1`: atualiza continuamente as informações no terminal
- `2`: mostra apenas os dados mais recentes

A qualquer momento pressione "q" para encerrar a captura.

Os dados da execução serão exibidos no terminal e salvos em "dados.csv".

#### dados.csv

Neste arquivo, estão salvos:

|Campo|Descrição|
|---|---|
|frame|Número do frame capturado|
|tempo_total|Tempo total de execução|
|fps|Frequência de captura entre frames consecutivos|
|intervalo_ms|Intervalo entre frames, em ms|
|fps_camera|Frequência informada pela câmera|

## 6. Agradecimentos
À Universidade Estadual Paulista (Unesp), à Faculdade de Engenharia de Bauru (FEB) e aos orientadores José de Souza Rodrigues e Kátia Lívia Zambon por permitirem a realização e o apoio à pesquisa.