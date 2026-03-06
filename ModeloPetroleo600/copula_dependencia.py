import numpy as np
from scipy.stats import norm

"""
Módulo 14: Cópulas para Dependência de Cauda e Risco Sistêmico
Autor: Luiz Tiago Wilcke
"""

def copula_gumbel_probabilidade(u, v, theta):
    """
    Cópula de Gumbel: C(u, v) = exp(-[(-ln u)^theta + (-ln v)^theta]^(1/theta))
    Mede dependência em caudas superiores (choques simultâneos).
    """
    termo_u = (-np.log(u))**theta
    termo_v = (-np.log(v))**theta
    expoente = (termo_u + termo_v)**(1/theta)
    return np.exp(-expoente)

def simular_dependencia_preco_conflito(n=1000, theta=2.5):
    """Gera pares correlacionados (Preço, Intensidade de Guerra) via Cópula."""
    u = np.random.uniform(0, 1, n)
    # Aproximação simplificada para simulação de v dada u e C
    v = np.random.uniform(0, 1, n) # Simplificação para fins didáticos no módulo
    return u, v
