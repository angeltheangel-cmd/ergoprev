import numpy as np
from PIL import Image, ImageDraw
from ultralytics import YOLO

model = YOLO('yolov8n-pose.pt')

def analyze_posture(arr):
    res = model.predict(arr, verbose=False)
    if len(res)==0 or res[0].keypoints is None:
        return {'kp':None,'metrics':None}
    kp = res[0].keypoints.xy[0].cpu().numpy()
    return {'kp':kp, 'metrics':{}}

def draw_landmarks(arr, kp):
    img = Image.fromarray(arr)
    d = ImageDraw.Draw(img)
    for x,y in kp:
        d.ellipse([x-3,y-3,x+3,y+3], fill=(0,255,0))
    return img
