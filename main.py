import cv2
import csv
import time
from src import camera
falhas_max = 10
url_IP_Webcam = "http://" + input("Insira o endereço no app IP Webcam (modelo xxx.xxx.xx.xxx:xxxx): ") + "/video"
#URL da câmera IP | IP Webcam no celular)
camera = camera.conectarCamera(url_IP_Webcam, falhas_max)
if camera is None:  #caso não conecte corretamente
    exit(1)

tempo_estabilizar = 5   #segundos

estabilizado = estabilizarCamera(camera, tempo_estabilizar)