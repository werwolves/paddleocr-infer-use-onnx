python predict_system.py --image_dir test_dir 
--det_model_dir ./weights/PP-OCRv5_server_det_infer.onnx 
--rec_model_dir ./weights/PP-OCRv5_server_rec_infer.onnx 
--cls_model_dir ./weights/ch_ppocr_mobile_v2.0_cls_infer.onnx 
--use_onnx True 
--use_gpu True 
--rec_char_dict_path ./ppocr/utils/dict/ppocrv5_dict.txt 