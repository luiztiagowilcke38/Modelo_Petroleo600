import numpy as np

"""
Módulo 12: Filtro de Kalman para Estimativa de Variáveis Latentes
Autor: Luiz Tiago Wilcke
"""

def filtro_kalman_petroleo(observacoes, variancia_processo, variancia_medicao):
    """
    Estima o 'preço justo' latente x_t a partir de preços spot ruidosos z_t.
    x_t = x_{t-1} + w_t (w_t ~ N(0, Q))
    z_t = x_t + v_t (v_t ~ N(0, R))
    """
    n = len(observacoes)
    estimativa_estado = np.zeros(n)
    erro_estimativa = np.zeros(n)
    
    # Inicialização
    estimativa_estado[0] = observacoes[0]
    erro_estimativa[0] = 1.0
    
    for t in range(1, n):
        # Predição
        pre_estado = estimativa_estado[t-1]
        pre_erro = erro_estimativa[t-1] + variancia_processo
        
        # Atualização (Ganho de Kalman)
        k = pre_erro / (pre_erro + variancia_medicao)
        estimativa_estado[t] = pre_estado + k * (observacoes[t] - pre_estado)
        erro_estimativa[t] = (1 - k) * pre_erro
        
    return estimativa_estado
