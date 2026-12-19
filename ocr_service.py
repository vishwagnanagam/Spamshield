import io, os
from dotenv import load_dotenv
from PIL import Image
load_dotenv()
MAX_BYTES = 5 * 1024 * 1024
class OCRError(Exception): pass

def extract_text(data: bytes):
    if len(data) > MAX_BYTES: raise OCRError("Image is larger than 5 MB.")
    try:
        Image.open(io.BytesIO(data)).verify()
        img = Image.open(io.BytesIO(data)).convert("RGB")
    except Exception:
        raise OCRError("That file is not a valid image.")
    if os.getenv("OCR_ENGINE", "tesseract").lower() == "easyocr":
        try:
            import easyocr, numpy as np # type: ignore
            text = "\n".join(easyocr.Reader(["en"], gpu=False).readtext(np.array(img), detail=0))
        except ImportError:
            raise OCRError("EasyOCR is not installed. Run: pip install easyocr")
    else:
        import pytesseract
        if os.getenv("TESSERACT_CMD"): pytesseract.pytesseract.tesseract_cmd = os.environ["TESSERACT_CMD"]
        try:
            text = pytesseract.image_to_string(img)
        except pytesseract.TesseractNotFoundError:
            raise OCRError("Tesseract OCR is not installed or not found. See the README (Step 4) or set TESSERACT_CMD in .env.")
    text = text.strip()
    if len(text) < 5: raise OCRError("No readable text was found in the screenshot.")
    return text
