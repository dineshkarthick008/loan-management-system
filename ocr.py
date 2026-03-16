import cv2
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_salary(image_path):

    img = cv2.imread(image_path)
    img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    gray = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31, 2
    )

    text = pytesseract.image_to_string(gray, config="--oem 3 --psm 6")

    numbers = re.findall(r'[\d,]+\.?\d*', text)

    salary = 0

    for num in numbers:
        clean = num.replace(",", "")
        try:
            value = float(clean)
            if 5000 <= value <= 200000:
                salary = int(value)
        except:
            continue

    return salary, text