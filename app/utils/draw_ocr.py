import cv2

def draw_ocr_boxes(image, results):

    for item in results:

        bbox = item["bbox"]
        text = item["text"]

        x1, y1 = bbox[0]
        x3, y3 = bbox[2]

        cv2.rectangle(image, (x1,y1), (x3,y3), (0,255,0), 2)

        cv2.putText(
            image,
            text,
            (x1, y1-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,0),
            2
        )

    return image