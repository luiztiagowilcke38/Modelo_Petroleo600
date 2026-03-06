import numpy as np

"""
Módulo 24: Transição Energética e Difusão de Inovações
Autor: Luiz Tiago Wilcke

Modelo de Difusão de Bass:
f(t) / (1 - F(t)) = p + q/M * F(t)
p: coeficiente de inovação, q: coeficiente de imitação, M: mercado potencial.
"""

def modelo_bass(t, p, q, m):
    """
    Calcula a fração acumulada de adoção F(t).
    F(t) = (1 - exp(-(p+q)t)) / (1 + (q/p)exp(-(p+q)t))
    """
    exp_term = np.exp(-(p + q) * t)
    f_t = (1 - exp_term) / (1 + (q / p) * exp_term)
    return m * f_t

def taxa_substituicao_combustivel(f_renovavel, custo_petroleo):
    """
    Derivada do market share em relação ao preço relativo.
    dS/dt = k * S * (1 - S) * ln(Pb/Pr)
    """
    k = 0.05
    custo_renovavel = 50.0 # USD/MWh eq
    v_substituicao = k * f_renovavel * (1 - f_renovavel) * np.log(custo_petroleo / custo_renovavel)
    return v_substituicao
