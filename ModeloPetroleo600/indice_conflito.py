import numpy as np

"""
Módulo 3: Índice de Conflito e Processos de Contagem de Poisson
Autor: Luiz Tiago Wilcke
"""

def calcular_intensidade_conflito(eventos_militares, janela_tempo):
    """
    Estima a intensidade (lambda) de um processo de Poisson para ataques.
    P(N(t) = k) = (exp(-lambda * t) * (lambda * t)^k) / k!
    """
    intensidade_lambda = np.sum(eventos_militares) / janela_tempo
    return intensidade_lambda

def indice_estresse_geopolitico(intensidade, baixas_log, escala_midiatica):
    """
    Modelo linear ponderado para o estresse geopolítico.
    S_t = alpha * lambda_t + beta * ln(B_t) + gamma * M_t
    """
    alpha, beta, gamma = 0.4, 0.35, 0.25
    monitoramento = alpha * intensidade + beta * np.log(baixas_log + 1) + gamma * escala_midiatica
    return monitoramento
