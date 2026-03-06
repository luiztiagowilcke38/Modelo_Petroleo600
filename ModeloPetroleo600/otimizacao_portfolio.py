import numpy as np

"""
Módulo 38: Otimização de Portfolio (Modelo Black-Litterman)
Autor: Luiz Tiago Wilcke

Combina o equilíbrio de mercado (CAPM) com opiniões (Views) do analista.
E[R] = [(tau * Sigma)^-1 + P^T Omega^-1 P]^-1 * [(tau * Sigma)^-1 Pi + P^T Omega^-1 Q]
"""

def black_litterman_retorno_esperado(matriz_cov, retornos_equilibrio, matriz_views, views, omega):
    """
    Pi: retornos de equilíbrio, P: matriz de views, Q: views, Omega: incerteza das views.
    """
    tau = 0.05
    sigma = matriz_cov
    pi = retornos_equilibrio
    p = matriz_views
    q = views
    
    # Inversas
    inv_tau_sigma = np.linalg.inv(tau * sigma)
    inv_omega = np.linalg.inv(omega)
    
    # Termo A: [(tau Sigma)^{-1} + P' Omega^{-1} P]^{-1}
    termo_a = np.linalg.inv(inv_tau_sigma + p.T @ inv_omega @ p)
    
    # Termo B: (tau Sigma)^{-1} Pi + P' Omega^{-1} Q
    termo_b = inv_tau_sigma @ pi + p.T @ inv_omega @ q
    
    retorno_bl = termo_a @ termo_b
    return retorno_bl

def variancia_portfolio(pesos, matriz_cov):
    return pesos.T @ matriz_cov @ pesos
