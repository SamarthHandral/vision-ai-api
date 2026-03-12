import cv2
import numpy as np

def read_image(file):

    contents = file.file.read()
    np_array = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(np_array, cv2.IMREAD_COLOR)

    return image