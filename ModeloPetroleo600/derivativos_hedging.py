import numpy as np
from scipy.stats import norm

"""
Módulo 30: Derivativos e Equações Diferenciais Parciais (Black-Scholes)
Autor: Luiz Tiago Wilcke

Equação BS PDE:
dC/dt + r*S*dC/dS + 0.5*sigma^2*S^2*d^2C/dS^2 - r*C = 0
"""

def preco_opcao_call(s, k, t, r, sigma):
    """
    Fórmula analítica de Black-Scholes.
    d1 = [ln(S/K) + (r + 0.5*sigma^2)T] / [sigma*sqrt(T)]
    d2 = d1 - sigma*sqrt(T)
    """
    d1 = (np.log(s / k) + (r + 0.5 * sigma**2) * t) / (sigma * np.sqrt(t))
    d2 = d1 - sigma * np.sqrt(t)
    
    preco = s * norm.cdf(d1) - k * np.exp(-r * t) * norm.cdf(d2)
    return preco

def calcular_gregas(s, k, t, r, sigma):
    """Calcula Delta, Gamma e Vega para hedging dinâmico."""
    d1 = (np.log(s / k) + (r + 0.5 * sigma**2) * t) / (sigma * np.sqrt(t))
    
    delta = norm.cdf(d1)
    gamma = norm.pdf(d1) / (s * sigma * np.sqrt(t))
    vega = s * norm.pdf(d1) * np.sqrt(t)
    
    return {'delta': delta, 'gamma': gamma, 'vega': vega}
