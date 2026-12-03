<h1 align="center">first-ocr</h1>

<p align="center">基于 Tesseract 和 Pillow 的简易 OCR 学习 Demo，读取本地图片并输出简体中文识别结果。</p>

<p align="center">
  <a href="ocr.py"><img src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3"></a>
  <a href="https://github.com/tesseract-ocr/tesseract"><img src="https://img.shields.io/badge/Tesseract-OCR-5A67D8?style=flat-square&amp;logo=tesseract&amp;logoColor=white" alt="Tesseract OCR"></a>
  <a href="https://python-pillow.org/"><img src="https://img.shields.io/badge/Pillow-Image-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Pillow image processing"></a>
  <a href="#环境要求"><img src="https://img.shields.io/badge/Language-chi_sim-2563eb?style=flat-square&amp;labelColor=555" alt="Simplified Chinese language pack"></a>
</p>

<p align="center">
  <a href="#环境要求">环境要求</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#项目结构">项目结构</a> ·
  <a href="#说明">说明</a>
</p>

> [!NOTE]
> 本项目用于学习 Tesseract 与 Pillow 的基础调用，未提供自动化测试，不承诺复杂版面或低质量图片的识别效果。

## 功能

| 能力 | 说明 |
|---|---|
| 本地图片读取 | 从脚本同目录读取 `ocr.png` |
| 中英文识别 | 使用 Tesseract 的 `chi_sim` 语言包 |
| 终端输出 | 将识别文本打印到终端 |

## 环境要求

- Python 3
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) 引擎
- Tesseract 简体中文语言包 `chi_sim`
- Python 依赖 `pillow` 和 `pytesseract`

安装 Python 依赖：

```bash
python -m pip install -r requirements.txt
```

验证 Tesseract 与语言包：

```bash
tesseract --version
tesseract --list-langs
```

如果 Tesseract 未加入系统 `PATH`，可在 `ocr.py` 中取消注释并修改路径：

```python
pytesseract.pytesseract.tesseract_cmd = r'<完整路径>\tesseract.exe'
```

## 快速开始

1. 克隆仓库。

   ```bash
   git clone https://github.com/foorgange/first-ocr.git
   cd first-ocr
   ```

2. 将待识别图片命名为 `ocr.png`，放在 `ocr.py` 同目录。仓库已包含一张示例图片，可直接替换。

3. 运行脚本。

   ```bash
   python ocr.py
   ```

4. 查看终端输出。脚本会打印一次带 `Recognized text:` 前缀的识别文本。

示例输入图片：

<p align="center">
  <img src="ocr.png" width="720" alt="first-ocr 示例输入图片">
</p>

## 项目结构

```text
first-ocr/
├── ocr.py              # OCR 识别脚本
├── ocr.png             # 示例输入图片
├── requirements.txt    # Python 依赖
└── README.md
```

## 说明

- 脚本固定读取 `ocr.png`，并使用 `--psm 6` 模式，适合格式相对简单的文本图片。
- 本项目是入门学习 Demo，未提供自动化测试，也未声明开源许可证。
