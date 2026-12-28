import glob

from fastapi import FastAPI
from analyse_img import AnalyzeImg
import pika
import uuid
from dotenv import load_dotenv
import os
import json

load_dotenv()
app = FastAPI()

img_analyzer = AnalyzeImg()
params = pika.ConnectionParameters(host="localhost", port=8081)
connection = pika.BlockingConnection(params)
channel = connection.channel()

channel.queue_declare(queue="ZP", durable=True)
@app.get("/analyze_img")
async def analyze_img(url: str):
    id_ = str(uuid.uuid4())
    payload = {
        "id": id_,
        "url": str(url),
    }
    channel.basic_publish(exchange='', routing_key='ZP', body= json.dumps(payload).encode('utf-8'))

    return {'id': id_}

@app.get("/check")
async def check(id : str):
    img_dir = os.getenv("IMG_PATH", "files/")
    matches = glob.glob(os.path.join(img_dir, f"{id}*"))

    if matches:
        return {"Number of people": matches[0].split('-')[-1].split('.')[0], "found": True}
    return {"found": False}
    #if os






