import cv2
import numpy as np

class Util:
    def __init__(self):
        pass

    @staticmethod
    def para_rgb(img_bgr: np.ndarray) -> np.ndarray:
        return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

    @staticmethod
    def para_bgr(img_rgb: np.ndarray) -> np.ndarray:
        return cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)
