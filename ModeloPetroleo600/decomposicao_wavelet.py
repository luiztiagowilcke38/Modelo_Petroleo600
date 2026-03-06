import numpy as np

"""
Módulo 33: Decomposição Wavelet (Haar) para Análise Multi-Escala
Autor: Luiz Tiago Wilcke

Transformada Wavelet Discreta (DWT):
Decompõe a série de preços em componentes de aproximacão (tendência) 
e detalhes (ruído/volatilidade).
"""

def dwt_haar_um_nivel(dados):
    """
    Implementação manual da Wavelet de Haar.
    Aprox = (x1 + x2) / sqrt(2)
    Detalhe = (x1 - x2) / sqrt(2)
    """
    n = len(dados)
    if n % 2 != 0: dados = dados[:-1]
    
    x1 = dados[0::2]
    x2 = dados[1::2]
    
    aproximacao = (x1 + x2) / np.sqrt(2)
    detalhes = (x1 - x2) / np.sqrt(2)
    
    return aproximacao, detalhes

def reconstruir_sinal(aproximacao, detalhes):
    """Inverte a DWT de Haar."""
    n = len(aproximacao) * 2
    reconstruido = np.zeros(n)
    
    reconstruido[0::2] = (aproximacao + detalhes) / np.sqrt(2)
    reconstruido[1::2] = (aproximacao - detalhes) / np.sqrt(2)
    
    return reconstruido
