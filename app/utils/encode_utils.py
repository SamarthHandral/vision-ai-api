import cv2
import base64

def encode_image(image):

    _, buffer = cv2.imencode(".jpg", image)

    encoded = base64.b64encode(buffer).decode("utf-8")

    return encoded