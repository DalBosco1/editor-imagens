import cv2
import numpy as np

class Transformacoes:
    def __init__(self):
        pass

    def rotacionar(self, img: np.ndarray, angulo_graus: float) -> np.ndarray:
        if abs(angulo_graus) < 1e-6:
            return img
        h, w = img.shape[:2]
        centro = (w / 2.0, h / 2.0)
        matriz = cv2.getRotationMatrix2D(centro, angulo_graus, 1.0)

        cos = abs(matriz[0, 0]); sin = abs(matriz[0, 1])
        novo_w = int((h * sin) + (w * cos))
        novo_h = int((h * cos) + (w * sin))

        matriz[0, 2] += (novo_w / 2) - centro[0]
        matriz[1, 2] += (novo_h / 2) - centro[1]

        return cv2.warpAffine(
            img, matriz, (novo_w, novo_h),
            flags=cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_REFLECT101
        )

    def escalar(self, img: np.ndarray, fator: float) -> np.ndarray:
        if abs(fator - 1.0) < 1e-6:
            return img
        h, w = img.shape[:2]
        novo_tam = (max(1, int(w * fator)), max(1, int(h * fator)))
        return cv2.resize(img, novo_tam, interpolation=cv2.INTER_LINEAR)

    def cisalhar(self, img: np.ndarray, shx: float, shy: float) -> np.ndarray:
        if abs(shx) < 1e-6 and abs(shy) < 1e-6:
            return img
        h, w = img.shape[:2]
        M = np.float32([[1, shx, 0],
                        [shy, 1, 0]])
        novo_w = int(w + abs(shx) * h)
        novo_h = int(h + abs(shy) * w)
        return cv2.warpAffine(
            img, M, (novo_w, novo_h),
            flags=cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_REFLECT101
        )

    def ajustar_brilho(self, img: np.ndarray, beta: float) -> np.ndarray:
        if abs(beta) < 1e-6:
            return img
        return cv2.convertScaleAbs(img, alpha=1.0, beta=beta)

    def ajustar_contraste(self, img: np.ndarray, alpha: float) -> np.ndarray:
        if abs(alpha - 1.0) < 1e-6:
            return img
        return cv2.convertScaleAbs(img, alpha=alpha, beta=0)

    def aplicar_gamma(self, img: np.ndarray, gamma: float) -> np.ndarray:
        if abs(gamma - 1.0) < 1e-6:
            return img
        g = max(gamma, 1e-8)
        inv = 1.0 / g
        tabela = (np.arange(256) / 255.0) ** inv
        tabela = np.clip(tabela * 255.0, 0, 255).astype("uint8")
        return cv2.LUT(img, tabela)

    def logaritmica(self, img: np.ndarray) -> np.ndarray:
        img_f = img.astype(np.float32) / 255.0
        c = 1.0 / np.log(1.0 + 1.0)
        out = c * np.log(1.0 + img_f)
        out = np.clip(out * 255.0, 0, 255).astype(np.uint8)
        return out

    def negativo(self, img: np.ndarray) -> np.ndarray:
        return cv2.bitwise_not(img)
