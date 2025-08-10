import numpy as np
from transformacoes import Transformacoes

class Pipeline:
    def __init__(self):
        self.t = Transformacoes()

    def aplicar(self,
                img_bgr: np.ndarray,
                angulo: float,
                escala: float,
                shx: float,
                shy: float,
                beta: float,
                alpha: float,
                gamma_val: float,
                usar_log: bool,
                usar_negativo: bool) -> np.ndarray:
        saida = img_bgr.copy()

        # parte geométrica
        saida = self.t.rotacionar(saida, angulo)
        saida = self.t.escalar(saida, escala)
        saida = self.t.cisalhar(saida, shx, shy)

        # parte de intensidade
        saida = self.t.ajustar_brilho(saida, beta)
        saida = self.t.ajustar_contraste(saida, alpha)
        saida = self.t.aplicar_gamma(saida, gamma_val)

        if usar_log:
            saida = self.t.logaritmica(saida)
        if usar_negativo:
            saida = self.t.negativo(saida)

        return saida
