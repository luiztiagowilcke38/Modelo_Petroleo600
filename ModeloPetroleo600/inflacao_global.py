import numpy as np

"""
Módulo 23: Inflação Global e Estimativa via GMM
Autor: Luiz Tiago Wilcke

Método dos Momentos Generalizados (GMM):
min J(theta) = g(theta)^T W g(theta)
Onde g(theta) são as condições de ortogonalidade.
"""

def condicao_momento_curva_phillips(parametros, inflacao, hiato_produto, choques):
    """
    pi_t = beta * E[pi_{t+1}] + kappa * x_t + epsilon_t
    g(theta) = E[ (pi_t - beta*pi_{t+1} - kappa*x_t) * Z_t ] = 0
    """
    beta, kappa = parametros
    erro = inflacao[:-1] - beta * inflacao[1:] - kappa * hiato_produto[:-1]
    return erro

def estimar_gmm_inflacao(dados_y, instrumentos):
    """
    Estimativa simplificada de dois estágios do GMM.
    W é a matriz de ponderação (identidade no primeiro estágio).
    """
    # Z'Y = Z'X * beta => beta_gmm = (X'Z (Z'Z)^{-1} Z'X)^{-1} X'Z (Z'Z)^{-1} Z'Y
    z = instrumentos
    x = dados_y['preditores']
    y = dados_y['alvo']
    
    pzt = x.T @ z @ np.linalg.inv(z.T @ z) @ z.T
    beta_gmm = np.linalg.inv(pzt @ x) @ pzt @ y
    return beta_gmm
