import numpy as np

"""
Módulo 31: Teoria do Valor Extremo (EVT) para Desastres Climáticos
Autor: Luiz Tiago Wilcke

Distribuição Generalizada de Valores Extremos (GEV):
F(x; mu, sigma, xi) = exp(-(1 + xi * (x-mu)/sigma)^(-1/xi))
xi: índice de cauda (Tail Index)
"""

def pdf_gev(x, mu, sigma, xi):
    """Calcula a densidade da GEV para modelagem de eventos raros."""
    z = (x - mu) / sigma
    if xi != 0:
        termo = (1 + xi * z)**(-1/xi)
        return (1/sigma) * termo**(xi + 1) * np.exp(-termo)
    else: # Caso Gumbel (xi -> 0)
        return (1/sigma) * np.exp(-z) * np.exp(-np.exp(-z))

def estimar_parametros_l_momentos(dados):
    """Estima mu, sigma, xi usando L-momentos (robusto a outliers)."""
    n = len(dados)
    dados_ordenados = np.sort(dados)
    l1 = np.mean(dados_ordenados)
    # Aproximação simplificada do segundo L-momento
    l2 = np.sum([( (2*i - n - 1) / (n * (n-1)) ) * dados_ordenados[i-1] for i in range(1, n+1)])
    return l1, l2 # Retorna estimadores de locação e escala
