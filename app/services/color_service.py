import cv2
import numpy as np

def detect_color(image):

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    avg_color = np.mean(hsv, axis=(0,1))

    hue = avg_color[0]

    if hue < 10:
        return "red"
    elif hue < 25:
        return "orange"
    elif hue < 35:
        return "yellow"
    elif hue < 85:
        return "green"
    else:
        return "unknown"