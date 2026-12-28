import cv2 as cv
import requests
import os

import json
import pika
import pathlib
from time import sleep

import mimetypes

MODEL = 'model/ssd_mobilenet_v1_coco_2017_11_17/frozen_inference_graph.pb'
CONFIG = 'model/ssd_mobilenet_v1_coco.pbtxt'



def download_img(img_url: str, id_: str = 'a'):
    response = requests.get(img_url, stream=True)

    if not response.ok:
        print(response)
        return None

    content_type = response.headers.get('Content-Type', '').split(';')[0].strip()
    ext = mimetypes.guess_extension(content_type) or '.jpg'

    filename = f'{str(os.getenv("IMG_PATH"))}{id_}{ext}'

    with open(filename, 'wb') as handle:
        for block in response.iter_content(1024):
            if not block:
                break
            handle.write(block)

    return filename

class AnalyzeImg:
    def __init__(self):
        self.cvModel = cv.dnn.readNetFromTensorflow(MODEL, CONFIG)

    def analyze_img(self, img_url: str, id_ : str):
        path = download_img(img_url, id_)
        img = cv.imread(path)
        self.cvModel.setInput(cv.dnn.blobFromImage(img, size=(300, 300), swapRB=True, crop=False))
        detections = self.cvModel.forward()
        suma = 0
        for i in detections[0,0,:,:]:
            score = i[2]
            if score > 0.2:
                suma+=1
        os.rename(path,  str(os.getenv("IMG_PATH")) +id_ + '-' + suma.__str__() + pathlib.Path(path).suffix)
        if os.path.exists(path):
            os.remove(path)
        return suma





if __name__ == "__main__":
    params = pika.ConnectionParameters(host="localhost", port=8081)
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    anlzImg = AnalyzeImg()
    channel.queue_declare(queue="ZP", durable=True)


    def callback (ch, method, properties, body):
        print(f"Otrzymano: {body.decode()}")
        body = body.decode()
        body = json.loads(body)
        retNum = anlzImg.analyze_img(body['url'], body['id'])
        chack = ch.basic_ack(delivery_tag=method.delivery_tag)
        print(f"Przetworzono: {body['url']}")
        pass

    channel.basic_qos(prefetch_count=1)
    channel.basic_consume('ZP', callback, auto_ack=False )
    try:
        channel.start_consuming()
    except KeyboardInterrupt:
        channel.stop_consuming()
    connection.close()
