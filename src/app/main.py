from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from pydantic import BaseModel
import numpy as np
import cv2
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/upload_image")
async def upload_image(file: UploadFile = File(...)):
    image = await file.read()
    img = cv2.imdecode(np.frombuffer(image, np.uint8), cv2.IMREAD_COLOR)
    
    return {"filename": file.filename, "size": len(image)}



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)