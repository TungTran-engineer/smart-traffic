import numpy as np
REGIONS = [
    np.array([[10, 400], [10, 265], [370, 130], [540, 130], [490, 400]]),
    np.array([[10, 400], [10, 265], [370, 130], [540, 130], [490, 400]])
]

PATH_VIDEOS = [
    "./video_test/Nguyễn Văn Linh.mp4",
    "./video_test/Nguyễn Hoàng.mp4"
]
meter_per_pixels = [0.03, 0.09, 0.3, 0.11, 0.06]
models_path = r'./AI models/model N/openvino models/best_int8_openvino_model'
device = 'cpu'