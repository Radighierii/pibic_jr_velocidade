import cv2
import csv
import time
from src import camera, video

#===============#
#   VARIÁVEIS   #
#===============#

falhasMax = 10
#numero de falhas máximas
falhas = 0
#numero de falhas
tempoEstabilizar = 5
#tempo em segundos desejado na estabilização da câmera (padrão 5s)
arquivoVideo = "captura.mp4"
#arquivo que o vídeo será salvo
tempoInicioCaptura = None
#tempo de início de captura

#===================#
#   CONFIGURAÇÃO    #
#===================#

urlIPWebcam = "http://" + input("Insira o endereço no app IP Webcam (modelo xxx.xxx.xx.xxx:xxxx): ") + "/video"
#URL da câmera IP | IP Webcam no celular)

cameraConectada = camera.conectarCamera(urlIPWebcam, falhasMax)
if cameraConectada is None:
    print("\n\nFalha na conexão. Abortando...\n")
    exit(1)
#verifica se a camera foi conectada corretamente

fpsTransmissao = cameraConectada.get(cv2.CAP_PROP_FPS)

estabilizado = camera.estabilizarCamera(cameraConectada, tempoEstabilizar)
if not estabilizado:
    print("\n\nFalha na estabilização. Abortando...")
    cameraConectada.release()
    exit(1)
#verifica se a estabilização ocorreu normalmente

videoConectado = video.inicializarVideo(cameraConectada, fpsTransmissao, arquivoVideo)
if videoConectado is None:
    print("\n\nFalha na inicialização do vídeo. Abortando...")
    cameraConectada.release()
    exit(1)
#verifica se o vídeo foi inicializado corretamente

op = input("Digite 1 para mostrar os dados continuamente ou 2 para mostrar apenas o atual\nOpcao: ")
#escolha de exibição de dados
#serve para escrever na mesma linha novamente ('\r')(ou não('\n'))
while not (op == '1' or op == '2'):
    op = input("Digite uma opcao valida! (1/2): ")
if op == '1':
    op = '\n'
else:
    op = '\r'

#=======================#
#   CAPTURA DE IMAGEM   #
#=======================#

while True:
#loop de captura principal
    capturaOk, frame = video.coletarFrames(cameraConectada, videoConectado)
    
    if not capturaOk:
    #verifica se a captura foi bem sucedida
        falhas += 1
        if falhas >= falhasMax:
            print("\n\nFalha na captura. Abortando...")
            cameraConectada.release()
            videoConectado.release()
            break
        continue

    falhas = 0
    tempoFrameAtual = time.perf_counter()
    #armazena o tempo atual (tempo de máquina, como millis() do Arduino)
    
    if tempoInicioCaptura is None:
    #se for a primeira captura
        tempoInicioCaptura = tempoFrameAtual
        tempoFrameAnterior = tempoFrameAtual
    tempoTotal = tempoFrameAtual - tempoInicioCaptura
    intervaloSeg = tempoFrameAtual - tempoFrameAnterior
    try:
        fps = 1 / intervaloSeg
    except ZeroDivisionError:
        fps = 0
    tempoFrameAnterior = tempoFrameAtual