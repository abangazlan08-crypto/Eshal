"""Remove light/grey smudges on the black hijab, frame by frame (user: "tudung yang ada kotoran warna putih
pastikan warna hitam selari").

The lit black hijab reads as dark grey (luma ~70-100), the marks as small brighter streaks on it. Inside fabric
(dark-grey, low-saturation neighbourhood, not skin) a morphological top-hat finds features brighter than the fabric
around them; those are pulled back to the fabric level (keeping a few levels so the pleats still read). Skin is
protected with a YCrCb mask, the white wall by its brightness, the mic by staying above y 1150."""
import sys
import cv2
import numpy as np

Y0, Y1 = 330, 1150          # head / hijab band in the 1080x1920 frame (mic starts below)


def clean(frame, strength=1.0):
    out = frame.copy()
    band = out[Y0:Y1]
    f = band.astype(np.float32)
    L = cv2.cvtColor(band, cv2.COLOR_RGB2GRAY).astype(np.float32)
    S = cv2.cvtColor(band, cv2.COLOR_RGB2HSV)[..., 1].astype(np.float32)
    ycc = cv2.cvtColor(band, cv2.COLOR_RGB2YCrCb)
    cr, cb = ycc[..., 1], ycc[..., 2]
    skin = ((cr > 135) & (cr < 180) & (cb > 77) & (cb < 132) & (L > 60)).astype(np.uint8)
    skin = cv2.dilate(skin, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    Lb = cv2.blur(L, (41, 41))
    Sb = cv2.blur(S, (41, 41))
    fabric = (Lb < 120) & (Sb < 60) & (skin == 0)
    opened = cv2.morphologyEx(L, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))
    opened = cv2.GaussianBlur(opened, (0, 0), 2)
    top = L - opened
    keep = 4.0 * np.tanh(np.maximum(top, 0) / 4.0)            # leave a hint of texture
    Lt = opened + keep
    w = np.clip((top - 6) / 10, 0, 1) * fabric * (S < 70)     # only clear bright, grey marks on fabric
    w = cv2.GaussianBlur(w.astype(np.float32), (0, 0), 1.5)[..., None] * strength
    ratio = (Lt / np.maximum(L, 1))[..., None]
    target = np.clip(f * ratio, 0, 255)
    band[:] = np.clip(f * (1 - w) + target * w, 0, 255).astype(np.uint8)
    return out


if __name__ == '__main__':
    from PIL import Image
    im = np.asarray(Image.open(sys.argv[1]).convert('RGB'))
    Image.fromarray(clean(im)).save(sys.argv[2])
