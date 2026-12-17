import cv2
import csv
import time
from src import (camera, video)

#===============#
#   VARIÁVEIS   #
#===============#

TEMPO_ESTABILIZAR = 5
#tempo em segundos desejado na estabilização da câmera (padrão 5s)
FALHAS_MAX = 10
#numero de falhas máximas
falhas = 0
#numero de falhas
arquivo_video = "captura.mp4"
#arquivo que o vídeo será salvo
tempo_inicio_captura = None
#tempo de início de captura
tempo_frame_anterior = None
#tempo do frame anterior
frames_totais = 0
#frames totais de execução

#===================#
#   CONFIGURAÇÃO    #
#===================#

url_ip_webcam = "http://" + input("Insira o endereço no app IP Webcam (modelo xxx.xxx.xx.xxx:xxxx): ") + "/video"
#URL da câmera IP | IP Webcam no celular)

print("\nConectando câmera...")
camera_conectada = camera.conectarCamera(url_ip_webcam, FALHAS_MAX)
if camera_conectada is None:
    print("\n\nFalha na conexão. Abortando...\n")
    exit(1)
#verifica se a camera foi conectada corretamente

fps_transmissao = camera_conectada.get(cv2.CAP_PROP_FPS)

print(f"\nEstabilizando câmera por {TEMPO_ESTABILIZAR} segundos...")
estabilizado = camera.estabilizarCamera(camera_conectada, TEMPO_ESTABILIZAR)
if not estabilizado:
    print("\n\nFalha na estabilização. Abortando...")
    camera_conectada.release()
    exit(1)
#verifica se a estabilização ocorreu normalmente

print("\nInicializando vídeo...")
video_conectado = video.inicializarVideo(camera_conectada, fps_transmissao, arquivo_video)
if video_conectado is None:
    print("\n\nFalha na inicialização do vídeo. Abortando...")
    camera_conectada.release()
    exit(1)
#verifica se o vídeo foi inicializado corretamente

print("\n\nConfiguração concluída.\n")

op = input("Digite 1 para mostrar os dados continuamente ou 2 para mostrar apenas o atual\nOpcao: ")
#escolha de exibição de dados
#serve para escrever na mesma linha novamente('\r') ou não('\n')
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
    captura_ok, frame = video.coletarFrames(camera_conectada, video_conectado)
    
    if not captura_ok:
    #verifica se a captura foi bem sucedida
        falhas += 1
        if falhas >= FALHAS_MAX:
            print("\n\nFalha na captura. Abortando...")
            camera_conectada.release()
            video_conectado.release()
            break
        continue

    falhas = 0

    frames_totais += 1
    #incrementa 1 à quantidade de frames

    tempo_frame_atual = time.perf_counter()
    #armazena o tempo atual (tempo de máquina, como millis() do Arduino)

    if tempo_frame_anterior is None:
    #se for a primeira captura
        tempo_inicio_captura = tempo_frame_atual
        tempo_frame_anterior = tempo_frame_atual
    tempo_total = tempo_frame_atual - tempo_inicio_captura
    #Δt total

    intervalo_ms = tempo_frame_atual - tempo_frame_anterior
    intervalo_seg = intervalo_ms * 1000
    #intervalo entre frames

    fps_instantaneo = 1 / tempo_total if tempo_total > 0 else 0
    fpsMedio = (frames_totais - 1) / tempo_total if tempo_total > 0 else 0

    tempo_frame_anterior = tempo_frame_atual
    #armazena o tempo atual para cálculos futuros