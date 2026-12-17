import cv2
import csv
import time
from src import (camera, video)

#===========#
# VARIÁVEIS #
#===========#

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

#==============#
# CONFIGURAÇÃO #
#==============#

url_ip_webcam = "http://" + input("Insira o endereço no app de captura (modelo xxx.xxx.xxx.xxx:xxxx): ") + "/video"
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

for _ in range(120):
        camera_conectada.grab()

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

#===================================#
# CAPTURA E ARMAZENAMENTO DE IMAGEM #
#===================================#

with open("dados.csv", 'w', newline="") as arquivo_dados:

    escritor = csv.writer(arquivo_dados)
    escritor.writerow(["Frame", "Tempo(s)", "Intervalo (ms)", "FPS Instantâneo", "FPS Médio"])

    while True:
    #loop de captura principal
        captura_ok, frame = camera_conectada.read()
        
        if not captura_ok:
        #verifica se a captura foi bem sucedida
            falhas += 1
            if falhas >= FALHAS_MAX:
                print("\n\nFalha na captura. Abortando...")
                break
            continue

        falhas = 0

        cv2.imshow("Captura", frame)
        #exibe a imagem

        #==================#
        # LÓGICA DOS DADOS #
        #==================#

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

        intervalo_seg = tempo_frame_atual - tempo_frame_anterior
        intervalo_ms = intervalo_seg * 1000
        #intervalo entre frames

        fps_instantaneo = 1 / intervalo_seg if intervalo_seg > 0 else 0
        fps_medio = (frames_totais - 1) / tempo_total if tempo_total > 0 else 0

        tempo_frame_anterior = tempo_frame_atual
        #armazena o tempo atual para cálculos futuros

        #====================#
        # EXIBIÇÃO DOS DADOS #
        #====================#

        print(f"{op}FPS instantaneo: {fps_instantaneo:.2f} fps | "
            f"FPS médio: {fps_medio:.2f} fps | "
            f"Intervalo entre frames: {intervalo_ms:.2f} ms\033[K", # \033[K apaga dados que ficam a mais na linha 
            end="", flush=True
        )

        #=========================#
        # ARMAZENAMENTO DOS DADOS #
        #=========================#

        escritor.writerow([
            frames_totais,
            tempo_total,
            intervalo_ms,
            fps_instantaneo,
            fps_medio
        ])
        #escreve no arquivo

        arquivo_dados.flush()
        #tranferência dos dados do buffer para o SO

        video_conectado.write(frame)

        tecla = cv2.waitKey(1) & 0xFF   #espera o input da tecla (retorna um INT)
                                        #0xFF serve para manter apenas 8 bits do código
        if tecla == ord('q'):           #ord serve para pegar o código int da tecla
            break

camera_conectada.release()
video_conectado.release()
cv2.destroyAllWindows()

if falhas >= FALHAS_MAX:
    print("Não foi possível fazer a apuração dos dados (ERROS DEMAIS).")
    exit(1)

elif frames_totais == 0:
    print("Nenhum frame foi capturado.")
    exit(1)

print("\nDADOS DO ULTIMO FRAME: ")
print(f"Último frame: {frames_totais}")
print(f"FPS Instantâneo: {fps_instantaneo} fps")
print(f"Intervalo (ms): {intervalo_ms} ms")

print("\nDADOS GERAIS: ")
print(f"FPS Médio: {fps_medio} fps")
print(f"Frames totais: {frames_totais}")
print(f"Tempo total: {tempo_total * 1000} ms")

print("INFORMAÇÕES SALVAS EM \"dados.csv\"")
input("Digite ENTER para finalizar.")