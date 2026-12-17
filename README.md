# Estudo do efeito da velocidade na aquisição de imagens em sistema de baixo custo

<img src="https://ismrquerytool.fct.unesp.br/assets/logoUnesp-DnApevcw.png" alt="Logo Unesp" width="375">

Desenvolvido por Davi Radighieri Martins, sob orientação de José de Souza Rodrigues e Kátia Lívia Zambon

---

## 1. Introdução

Este projeto faz parte de uma pesquisa maior que busca desenvolver soluções de baixo custo utilizando Inteligência Artificial (IA) para reconhecer gotas em processos de pulverização agrícola.

A finalidade desta parte é testar o efeito da velocidade na aquisição e tratamento de imagens com tecnologia barata para encontrar um ponto ótimo da qualidade final do tratamento de imagem por IA.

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

- Captura de vídeo por meio do aplicativo IP Webcam;
- Exibição de vídeo;
- Cálculo de FPS instantâneo e médio;
- Medição de intervalo entre frames;
- Armazenamento do vídeo capturado em formato MP4;
- Armazenamento dos dados obtidos para CSV.

## 5. Instalação e execução

### Compatibilidade

O projeto foi testado apenas em ambientes Windows. Outros sistemas operacionais talvez não funcionem.

### Requisitos

- Python instalado;
- Pip (gerenciador de pacotes do Python);
- Um dispositivo que forneça uma fonte de vídeo pela rede (preferencialmente pelo app "IP Webcam").

### Instalação das dependências

1. Instale Python utilizando (recomenda-se versões estáveis e recentes):

https://www.python.org/downloads/

2. Instale PyInstaller usando:
```bash
python -m pip install pyinstaller
```

3. Instale o OpenCV utilizando:

```bash
python -m pip install opencv-python
```


### Compilando

Para gerar/atualizar o executável (após alteração do código-fonte), utilize:

```bash
python -m PyInstaller --clean --onefile --collect-all cv2 --distpath . main.py
```

### Execução

#### Conexão
- Abra o app IP Webcam (ou outro app de transmissão de imagem pela rede);
- Garanta que tanto o dispositivo de captura como o computador estejam conectados à mesma rede;
- Inicie o servidor e procure o endereço IP fornecido.

No início da execução, será solicitado o endereço fornecido pelo app de captura.

Utilize o formato: 

`xxx.xxx.xxx.xxx:xxxx`.

#### Exibição dos dados

Em seguida, informe como deseja visualizar os dados:
- `1`: exibe cada medição em uma nova linha
- `2`: atualiza as informações na mesma linha, apenas com a medição mais recente

#### Encerrando o programa

A qualquer momento pressione "q" com a janela de captura ativa para encerrar a captura.

#### Armazenamento

O vídeo da captura é salvo em "captura.mp4"

Os dados da execução serão exibidos no terminal e salvos em "dados.csv".

Ambos os arquivos serão salvos no diretório de trabalho do programa.

#### dados.csv

Neste arquivo, estão salvos:

|Campo|Descrição|
|---|---|
|Frame|Número do frame capturado|
|Tempo (s)|Tempo total decorrido desde o primeiro frame|
|Intervalo (ms)|Intervalo entre o frame atual e o anterior|
|FPS Instantâneo|Frequência de captura com base no intervalo entre frames consecutivos|
|FPS Médio|Frequência média de captura considerando o tempo decorrido desde o primeiro frame|

## 6. Agradecimentos
À Universidade Estadual Paulista (Unesp), à Faculdade de Engenharia de Bauru (FEB) e aos orientadores José de Souza Rodrigues e Kátia Lívia Zambon por permitirem a realização e o apoio à pesquisa.