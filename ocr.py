from pathlib import Path

import pytesseract
from PIL import Image


# 如果不是全局安装了tesseract，而是安装在特定路径下，需要指定路径
# pytesseract.pytesseract.tesseract_cmd = r'<完整路径>\tesseract.exe'

# 打开脚本同目录的图像文件
with Image.open(Path(__file__).with_name("ocr.png")) as img:
    # 使用Tesseract进行OCR处理
    text = pytesseract.image_to_string(img, lang='chi_sim', config='--psm 6')

# 输出识别的文字
print("Recognized text:", text)
