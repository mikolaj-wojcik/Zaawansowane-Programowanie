import cv2 as cv
import requests
import os

MODEL = 'model/ssd_mobilenet_v1_coco_2017_11_17/frozen_inference_graph.pb'
CONFIG = 'model/ssd_mobilenet_v1_coco.pbtxt'


def download_img(img_url: str):
    filename = 'files/' + img_url.split('/')[-1]
    with open(filename, 'wb') as handle:
        response = requests.get(img_url, stream=True)

        if not response.ok:
            print(response)

        for block in response.iter_content(1024):
            if not block:
                break

            handle.write(block)

    return filename


class AnalyzeImg:
    def __init__(self):
        self.cvModel = cv.dnn.readNetFromTensorflow(MODEL, CONFIG)

    def analyze_img(self, img_url: str):
        path = download_img(img_url)
        img = cv.imread(path)
        self.cvModel.setInput(cv.dnn.blobFromImage(img, size=(300, 300), swapRB=True, crop=False))
        detections = self.cvModel.forward()
        suma = 0
        for i in detections[0,0,:,:]:
            score = i[2]
            if score > 0.2:
                suma+=1

        if os.path.exists(path):
            os.remove(path)
        return suma


