import cv2
import time
def conectarCamera(url, falhasMax):
    falhas = 0
    while True:
    #loop de conexão
        camera = cv2.VideoCapture(url)
        #inicia a captura de vídeo da câmera padrão
        #camera = fonte de vídeo

        if not camera.isOpened():
        #verifica se a câmera foi aberta corretamente
            camera.release()
            falhas += 1
            if falhas >= falhasMax:
                return None
        else:
            break

    return camera

def estabilizarCamera(camera, tempoEstabilizacao):
    falhas = 0
    tempoInicio = time.perf_counter()
    #time.perf_counter() pega o tempo atual em s

    while time.perf_counter() - tempoInicio < tempoEstabilizacao:
    #repete enquanto o delta t for menor do que o desejado
        capturaOk, frame = camera.read()
        if not capturaOk:
        #verifica se a captura ocorreu normalmente
            falhas += 1
            if falhas >= 10:
                return False
        else:
            falhas = 0

    return True