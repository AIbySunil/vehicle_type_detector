from ultralytics import YOLO

model = YOLO("D:/model_type_detector/model/yolo26_1000best.pt")

model.predict(
    source = "",
    conf = 0.25,
    save=True
)
print("output saved successfully")