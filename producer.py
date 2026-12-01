from fastapi import FastAPI
from analyse_img import AnalyzeImg
app = FastAPI()
img_analyzer = AnalyzeImg()

@app.get("/analyze_img")
async def analyze_img(url: str):
    number = img_analyzer.analyze_img(url)
    return {"number": number}
