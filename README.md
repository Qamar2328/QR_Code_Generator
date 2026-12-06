# QR Code Generator

## Description
This is a simple Python program that creates a scannable QR code for a website URL and saves it as a PNG image.

## Features
- Generates QR codes for website URLs.
- Adds `https://` when the user does not enter a protocol.
- Checks whether the URL input is empty.
- Saves the QR code as `website_qr.png`.
- Uses black QR squares on a white background.

## Requirements
- Python 3
- qrcode
- Pillow

## Installation
Open a terminal in this folder and run:

```bash
pip install "qrcode[pil]"
```

## How to Run
1. Keep `main.py` and `QRGEN.py` in the same folder.
2. Run:

```bash
python main.py
```

3. Enter `Y` when asked whether you want to make a QR code.
4. Enter a website URL, for example `google.com`.
5. The generated QR code will be saved as `website_qr.png`.

## Example
Input:
```text
Would you like to make a QR code to a site? Y/N: Y
Enter the website URL: google.com
```

Output:
```text
Saved scannable PNG image to website_qr.png
```
