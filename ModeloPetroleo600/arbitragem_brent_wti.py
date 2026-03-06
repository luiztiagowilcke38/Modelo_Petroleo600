import numpy as np

"""
Módulo 29: Cointegração e Modelo de Correção de Erros (ECM)
Autor: Luiz Tiago Wilcke

Preço_Brent e Preço_WTI tendem a caminhar juntos no longo prazo.
Delta y_t = alpha * (y_{t-1} - beta*x_{t-1}) + gamma * Delta x_t + epsilon_t
"""

def testar_cointegracao_johansen(serie_a, serie_b):
    """
    Abordagem simplificada de Engle-Granger (dois passos).
    1. Regressão de longo prazo: y = beta * x + u
    2. Teste ADF nos resíduos u.
    """
    x = np.column_stack([np.ones(len(serie_b)), serie_b])
    beta_lp = np.linalg.inv(x.T @ x) @ x.T @ serie_a
    residuos = serie_a - (x @ beta_lp)
    
    return beta_lp, residuos

def estimar_ecm(delta_a, delta_b, residuos_defasados):
    """
    Estima a velocidade de ajuste (alpha) ao equilíbrio de longo prazo.
    """
    x = np.column_stack([residuos_defasados, delta_b])
    coeficientes = np.linalg.inv(x.T @ x) @ x.T @ delta_a
    
    velocidade_correcao = coeficientes[0] # alpha
    impacto_curto_prazo = coeficientes[1] # gamma
    
    return velocidade_correcao, impacto_curto_prazo
