import numpy as np

"""
Módulo 34: Testes de Causalidade de Granger Multivariados
Autor: Luiz Tiago Wilcke

Hipótese Nula (H0): X não causa Granger Y.
Teste F baseado na redução da soma dos quadrados dos resíduos (SSR).
"""

def calcular_ssr(y, x):
    """Soma dos Quadrados dos Resíduos via OLS."""
    beta = np.linalg.pinv(x.T @ x) @ x.T @ y
    residuos = y - x @ beta
    return np.sum(residuos**2)

def teste_causalidade_granger(serie_y, serie_x, p_lag=2):
    """
    Compara Modelo Restrito (apenas Y defasado) vs Irrestrito (Y e X defasados).
    F = [(SSR_r - SSR_u) / p] / [SSR_u / (n - 2p - 1)]
    """
    n = len(serie_y)
    y = serie_y[p_lag:]
    
    # Modelo Restrito
    x_r = np.column_stack([np.ones(n - p_lag)] + [serie_y[p_lag-i:-i] for i in range(1, p_lag+1)])
    ssr_r = calcular_ssr(y, x_r)
    
    # Modelo Irrestrito
    x_u = np.column_stack([x_r] + [serie_x[p_lag-i:-i] for i in range(1, p_lag+1)])
    ssr_u = calcular_ssr(y, x_u)
    
    df1 = p_lag
    df2 = n - 2 * p_lag - 1
    estatistica_f = ((ssr_r - ssr_u) / df1) / (ssr_u / df2)
    
    return estatistica_f
