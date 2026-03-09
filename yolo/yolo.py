from ultralytics import YOLO

# Load a pretrained YOLOv8 model
model = YOLO("yolo26n.pt")   

# Train the model
model.train(
    data="data/data.yaml",  # path to your yaml
    epochs=10,                      # number of training epochs
    imgsz=640,                       # image size
    batch=16,                        # batch size
    device="cpu"                        # GPU (use "cpu" if no GPU)
)