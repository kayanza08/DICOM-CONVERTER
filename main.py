import os
import pydicom
import numpy as np
import cv2

def apply_windowing(img, ds):
    try:
        center = ds.WindowCenter
        width = ds.WindowWidth
        if isinstance(center, pydicom.multival.MultiValue):
            center = center[0]
        if isinstance(width, pydicom.multival.MultiValue):
            width = width[0]
        img = np.clip(img, center - width / 2, center + width / 2)
        img = (img - (center - width / 2)) / width * 255.0
        return np.clip(img, 0, 255).astype(np.uint8)
    except:
        return normalize(img)

def normalize(img, low_percentile=1, high_percentile=99):
    low = np.percentile(img, low_percentile)
    high = np.percentile(img, high_percentile)
    img = np.clip(img, low, high)
    img = (img - low) / (high - low) * 255.0
    return img.astype(np.uint8)

def apply_clahe(img):
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(img)

def gamma_correction(img, gamma=1.2):
    inv_gamma = 1.0 / gamma
    table = np.array([((i / 255.0) ** inv_gamma) * 255
                      for i in np.arange(256)]).astype("uint8")
    return cv2.LUT(img, table)

def unsharp_mask(img, strength=1.5):
    blurred = cv2.GaussianBlur(img, (0, 0), 3)
    sharp = cv2.addWeighted(img, 1 + strength, blurred, -strength, 0)
    return sharp

def enhance_dicom_image(dcm_path, output_path):
    try:
        ds = pydicom.dcmread(dcm_path)
        img = ds.pixel_array.astype(np.float32)

      
        img = apply_windowing(img, ds)

        if ds.PhotometricInterpretation == "MONOCHROME1":
            img = 255 - img

        img = apply_clahe(img)
        img = gamma_correction(img, gamma=1.2)
        img = unsharp_mask(img, strength=1.2)

        cv2.imwrite(output_path, img)
        print(f"[✓] Saved: {output_path}")

    except Exception as e:
        print(f"[!] Error: {e}")

def convert_all_dicom(input_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    for fname in os.listdir(input_dir):
        if fname.lower().endswith(".dcm"):
            dcm_path = os.path.join(input_dir, fname)
            output_path = os.path.join(output_dir, fname.replace('.dcm', '.png'))
            enhance_dicom_image(dcm_path, output_path)

if __name__ == "__main__":
    input_dir = r"C:\Users\hp\Desktop\Dicom-Converter-main\dcm"
    output_dir = r"C:\Users\hp\Desktop\Dicom-Converter-main\output_png"
    convert_all_dicom(input_dir, output_dir)
