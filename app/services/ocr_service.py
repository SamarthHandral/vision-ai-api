import easyocr

reader = easyocr.Reader(['en'])

def extract_text(image):

    results = reader.readtext(image)

    output = []

    for bbox, text, conf in results:

        # convert numpy numbers to Python ints
        bbox_clean = [[int(x), int(y)] for x, y in bbox]

        output.append({
            "text": text,
            "confidence": float(conf),
            "bbox": bbox_clean
        })

    return output