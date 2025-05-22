import onnx
from onnxruntime_tools import optimizer

# 加载模型
# model = onnx.load("D:\projects\RFID\OCR\paddleocr-det-mulcls-use-onnx\det_onnx\hou-inference-textloc-mulcls-old.onnx")

# 待优化模型
optimized_model = optimizer.optimize_model("weights\PP-OCRv5_server_rec_infer.onnx")

# 保存优化后的模型
onnx.save(optimized_model.model, "weights\PP-OCRv5_server_rec_infer_1.onnx")