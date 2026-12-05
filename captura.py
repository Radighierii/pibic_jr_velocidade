import cv2  #captura e manipulação de imagens
import csv
#import numpy as np  #contas matemáticas
import time #tempo

url_IP_Webcam = "http://" + input("Insira o endereço no app IP Webcam (modelo xxx.xxx.xx.xxx:xxxx): ") + "/video"
#URL da câmera IP | IP Webcam no celular)

falhas_max = 10
falhas = 0

while True:
    camera = cv2.VideoCapture(url_IP_Webcam)    #inicia a captura de vídeo da câmera padrão
                                    #camera = fonte de vídeo

    if not camera.isOpened(): #verifica se a câmera foi aberta corretamente
        camera.release()
        print("\n\nCamera nao abriu corretamente\n")
        falhas += 1
        if falhas >= falhas_max:
            print("\n\nFalhas demais. Abortando...\n")
            exit(1)
    else:
        falhas = 0
        break

falhas = 0

op = input("Digite 1 para mostrar os dados continuamente ou 2 para mostrar apenas o atual\nOpcao: ")
while not (op == '1' or op == '2'):
    op = input("Digite uma opcao valida! (1/2): ")
#serve para escrever na mesma linha novamente(ou não)
if op == '1':
    op = '\n'
else:
    op = '\r'

fps_camera = camera.get(cv2.CAP_PROP_FPS)   #pega a frequencia da camera
if(fps_camera <= 0):
    print("\n\nErro na obtencao da frequencia! (=0)\n")

tempo_inicio = time.perf_counter() #perf_counter() retorna o tempo da MÁQUINA, não do relógio (igual millis())
frames_totais = 0

with open("dados.csv", 'w', newline="") as arquivo_dados:   #abre o arquivo dos dados salvos
    writer = csv.DictWriter(arquivo_dados, 
                            fieldnames=["frame", "tempo_total", "fps", "intervalo_ms", "fps_camera"])
    #define que será salvo como dicionário

    writer.writeheader() #escreve cabecalho

    primeiro_frame = True

    while True: #loop de captura
        captura_ok, frame = camera.read()   #captura o primeiro frame da câmera

        if not captura_ok: 
            print("\n\nErro na captura\n")
            falhas += 1
            if falhas >= falhas_max:
                print("\n\nFalhas demais. Abortando...")
                break
            continue

        falhas = 0

        frames_totais += 1

        tempo_atual = time.perf_counter() #pega o tempo atual
        tempo_total = tempo_atual - tempo_inicio
        fps = None
        fps_medio = None
        intervalo_ms = None

        if primeiro_frame:
            tempo_anterior = tempo_atual
            primeiro_frame = False
        else:
            tempo_decorrido = tempo_atual - tempo_anterior #acha o delta T
            tempo_anterior = tempo_atual #salva para próxima iteração
            intervalo_ms = tempo_decorrido * 1000 #time.perf_counter() retorna em segundos, precisa em ms
            fps = (1 / tempo_decorrido) if tempo_decorrido > 0 else 0 #fps = 1 / delta T
            fps_medio = ((frames_totais - 1)  / (tempo_atual - tempo_inicio)) if tempo_atual - tempo_inicio > 0 else 0
            #frames totais começa em 1; não pode dividir por 0 (instante de abertura, improvável)

        cv2.imshow("Captura", frame)    #exibe a imagem
        
        print(f"{op}FPS: {fps if fps is None else f'{fps:.2f}'} fps | " 
              f"FPS médio: {fps_medio if fps_medio is None else f'{fps_medio:.2f}'} fps | " 
              f"Intervalo: {intervalo_ms if intervalo_ms is not None else '--'} ms", 
              end="", flush=True
              )

        writer.writerow({"frame":frames_totais, 
                         "tempo_total":tempo_total * 1000, 
                         "fps": fps, 
                         "intervalo_ms":intervalo_ms, 
                         "fps_camera":fps_camera
                         })     #escreve no arquivo

        arquivo_dados.flush()   #dados salvos indevidamente na memória vão pro arquivo

        tecla = cv2.waitKey(1) & 0xFF   #espera o input da tecla (retorna um INT)
                                        #0xFF serve para manter apenas 8 bits do código
        if tecla == ord('q'): #ord serve para pegar o código int da tecla
            break

camera.release()    #libera a câmera
cv2.destroyAllWindows() #fecha todas as  janelas

if falhas >= falhas_max:
    print("Não foi possível fazer a apuração dos dados (ERROS DEMAIS)")
else:
    print("DADOS DO ULTIMO FRAME: ")
    print({"frame":frames_totais, 
        "fps": fps, 
        "intervalo_ms":intervalo_ms
        })

    print("\nDADOS GERAIS: ")
    print({"fps_medio":fps_medio, 
        "frames_totais":frames_totais,
        "tempo_total":tempo_total * 1000, 
        "fps_camera":fps_camera
        })

    print("INFORMAÇÕES SALVAS EM \"dados.csv\"")
    input("Digite ENTER para finalizar.")