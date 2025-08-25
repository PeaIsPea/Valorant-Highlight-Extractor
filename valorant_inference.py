import torch
from ultralytics import YOLO



model = YOLO("models/best.pt")

device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

results = model.predict("input_videos/videos.mp4", save=True,device=device,project='my_results', name='video_1_prediction')
print(results[0])
print("------------------------->")
for box in results[0].boxes:
    print(box)

