import numpy as np
import pandas as pd

"""
Módulo 2: Processamento de Séries Temporais de Dados Históricos
Autor: Luiz Tiago Wilcke
"""

def gerar_serie_temporal_sintetica(n_dias=1000):
    """
    Gera uma série temporal de preços do petróleo com movimento Browniano geométrico.
    dS_t = mu * S_t * dt + sigma * S_t * dW_t
    """
    media_deriva = 0.0001
    volatilidade_diaria = 0.015
    preco_inicial = 60.0 # Preço pré-conflito
    
    intervalo_tempo = np.linspace(0, 1, n_dias)
    caminho_wiener = np.random.standard_normal(size=n_dias)
    caminho_wiener = np.cumsum(caminho_wiener) * np.sqrt(1/n_dias)
    
    precos = preco_inicial * np.exp((media_deriva - 0.5 * volatilidade_diaria**2) * 
                                    intervalo_tempo + volatilidade_diaria * caminho_wiener)
    
    return pd.Series(precos, name="preco_petroleo")

def calcular_retornos_logaritmicos(serie_precos):
    """Calcula retornos logarítmicos: r_t = ln(P_t / P_{t-1})"""
    return np.log(serie_precos / serie_precos.shift(1)).dropna()
