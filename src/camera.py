import cv2
import time
def conectarCamera(url, falhas_max):
    falhas = 0
    while True:
        camera = cv2.VideoCapture(url)    #inicia a captura de vídeo da câmera padrão
                                                    #camera = fonte de vídeo

        if not camera.isOpened():   #verifica se a câmera foi aberta corretamente
            camera.release()
            print("\n\nCâmera não abriu corretamente\n")
            falhas += 1
            if falhas >= falhas_max:
                print("\n\nFalhas demais. Abortando...\n")
                return None
        else:
            break
    return camera

def estabilizarCamera(camera, tempo_estabilizacao):
    falhas = 0
    tempo_inicio = time.perf_counter()
    while time.perf_counter() - tempo_inicio < tempo_estabilizacao:
        captura_ok, frame = camera.read()
        if not captura_ok:
            falhas += 1
            if falhas >= 10:
                return False
        else:
            falhas = 0

    return True