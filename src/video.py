import cv2
from math import isfinite
def inicializarVideo(camera, fps_camera, arquivo_video):
    if fps_camera <= 0 or not isfinite(fps_camera):
        return None
    #fps deve ser um valor válido
    largura = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
    altura = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
    #inicializa a altura e a largura da captura
    
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    #define o codigo de 4 caracteres "mp4v"

    video = cv2.VideoWriter(arquivo_video, 
                            fourcc, 
                            fps_camera,
                            (largura, altura))
    #inicializa o armazenamento de vídeo. Passa:
    #1- nome do arquivo que armazenará o vídeo;
    #2- fourcc obtido acima;
    #3- fps utilizado na reprodução de vídeo;
    #4- tuple de largura e altura.

    if video.isOpened():
        return video
    #verifica se o vídeo esta aberto e funcionando
    else:
        return None

def coletarFrames(camera, video):
    captura_ok, frame = camera.read()

    if captura_ok:
    #verifica se houve erro na captura
        video.write(frame)

    return captura_ok, frame