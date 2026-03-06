import numpy as np

"""
Módulo 5: Prêmio de Risco Geopolítico via GARCH(1,1)
Autor: Luiz Tiago Wilcke
"""

def modelo_garch_simplificado(retornos, omega, alpha, beta):
    """
    Estima a variância condicional: sigma_t^2 = omega + alpha * r_{t-1}^2 + beta * sigma_{t-1}^2
    """
    n = len(retornos)
    variancia_condicional = np.zeros(n)
    variancia_condicional[0] = np.var(retornos)
    
    for t in range(1, n):
        variancia_condicional[t] = omega + alpha * retornos[t-1]**2 + beta * variancia_condicional[t-1]
        
    return variancia_condicional

def premio_risco_geopolitico(volatilidade, fator_intensidade_guerra):
    """Calcula o prêmio de risco adicional sobre o preço spot."""
    # Equação: Pi = v_t * phi_guerra * (1 + delta)
    delta_estresse = 0.15
    return volatilidade * fator_intensidade_guerra * (1 + delta_estresse)
