📁 DICOM to PNG Enhancer – README
=================================

This script processes raw DICOM (.dcm) medical images and converts them into high-quality PNG images with enhanced visualization using several techniques such as windowing, CLAHE, gamma correction, and unsharp masking.

It helps improve visibility of structures in chest X-rays and other grayscale medical scans.

--------------------------------------------

⚙️ HOW TO USE
===============
1. Place your DICOM files in the `dcm/` folder.
2. Update the `input_dir` and `output_dir` paths in the script.
3. Run the script with:
    python main.py
4. The output PNGs will be saved in the output directory with enhancements applied.

You can also integrate this into a GUI or automated batch pipeline.

--------------------------------------------

🛠️ REQUIREMENTS
==================
- Python 3.x
- OpenCV (`cv2`)
- NumPy
- pydicom

Install the requirements using:
    pip install opencv-python pydicom numpy

--------------------------------------------

🔧 PARAMETERS USED
======================

📌 1. CLAHE (Contrast Limited Adaptive Histogram Equalization)
    - `clipLimit=2.0`: Controls contrast enhancement (higher → more contrast)
    - `tileGridSize=(8,8)`: Divides image into 8x8 blocks for local enhancement

📌 2. Gamma Correction
    - `gamma=1.2`: Adjusts midtone brightness (higher → brighter)
    - Uses a lookup table to remap pixel intensity.

📌 3. Unsharp Mask
    - `strength=1.5`: Sharpens fine details by blending the original and blurred image.

📌 4. Windowing
    - Uses DICOM `WindowCenter` and `WindowWidth` when available.
    - Enhances image contrast based on medical metadata.

📌 5. Percentile Normalization (Fallback)
    - Clips pixel values between 1st and 99th percentiles.
    - Useful if DICOM metadata is missing or incorrect.
    
--------------------------------------------

💡 TIPS FOR BETTER RESULTS
=============================

- Try adjusting CLAHE:
    - `clipLimit=3.0` and `tileGridSize=(4,4)` for stronger enhancement.
    - `tileGridSize=(16,16)` for smoother output.

- For overly dark/bright images, experiment with:
    - `gamma=1.0` to preserve natural brightness.
    - `unsharp_mask(img, strength=1.0)` to reduce edge sharpness.

- Always use 8-bit output for compatibility (`uint8`).
- For high-res medical review, save in PNG or TIFF instead of JPEG.

--------------------------------------------

📝 Example Directory Structure
===============================
Dicom-Converter-main/
├── dcm/
│   ├── image1.dcm
│   └── image2.dcm
├── output_png/
├── main.py
