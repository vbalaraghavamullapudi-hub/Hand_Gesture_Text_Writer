# Hand Gesture Text Writer

A webcam-based hand gesture drawing app that lets you draw on the screen with your fingers and save the drawing as an image for OCR text extraction.

## Features
- Detects up to two hands using MediaPipe
- Draws on a canvas when the index finger is raised
- Supports clearing the canvas, saving the drawing, and reading text from the saved image
- Includes a fullscreen toggle for the webcam window

## Requirements
- Python 3.10+
- A working webcam
- Tesseract OCR installed on your system for text recognition

## Setup
1. Open the project folder.
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install the required packages:
   ```powershell
   pip install -r requirements.txt
   ```
4. Install Tesseract OCR on Windows:
   ```powershell
   winget install --id UB-Mannheim.TesseractOCR -e
   ```

## Run the app
```powershell
python test.py
```

## Controls
- `c`: Clear the drawing canvas
- `s`: Save the current drawing to drawing.png
- `r`: Read text from the saved drawing using OCR
- `f`: Toggle fullscreen mode
- `Esc`: Exit the app

## Notes
- The app uses your computer camera, so make sure camera access is allowed.
- If OCR does not work, verify that Tesseract is installed and available in your system PATH.
