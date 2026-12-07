
from ultralytics import YOLO
import onnx
import yaml

with open("skill11_export_config.yaml", "r") as f:
    config = yaml.safe_load(f)

model = YOLO(config["model"])

onnx_path = model.export(
    format=config["format"],
    imgsz=config["imgsz"],
    opset=config["opset"],
    dynamic=config["dynamic"],
    simplify=config["simplify"],
    batch=config["batch"],
    device=config["device"]
)

onnx_model = onnx.load(onnx_path)
onnx.checker.check_model(onnx_model)

print("Skill-11 ONNX export successful")
print("ONNX graph validation passed")
