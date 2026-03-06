import numpy as np

"""
Módulo 36: Geometria Referencial e Econometria Espacial
Autor: Luiz Tiago Wilcke

Estatística de Moran (I):
I = (n/W) * [sum_i sum_j w_ij (z_i * z_j)] / [sum_i z_i^2]
z_i = x_i - x_media
"""

def calcular_indice_moran(valores, matriz_pesos):
    """Mede a autocorrelação espacial (clumping) de preços regionais."""
    n = len(valores)
    media = np.mean(valores)
    z = valores - media
    
    numerador = 0
    for i in range(n):
        for j in range(n):
            numerador += matriz_pesos[i, j] * z[i] * z[j]
            
    denominador = np.sum(z**2)
    soma_pesos = np.sum(matriz_pesos)
    
    moran_i = (n / soma_pesos) * (numerador / denominador)
    return moran_i

def gerar_matriz_contiguidade(n):
    """Gera matriz de pesos espaciais baseada em distância inversa."""
    w = np.random.rand(n, n)
    np.fill_diagonal(w, 0)
    w = (w + w.T) / 2 # Simétrica
    return w / np.sum(w, axis=1)[:, None] # Normalizada por linha
