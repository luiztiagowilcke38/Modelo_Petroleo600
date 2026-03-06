import numpy as np

"""
Módulo 21: Modelagem Macro-Câmbio via Vetores Autorregressivos (VAR)
Autor: Luiz Tiago Wilcke

Equação Estrutural:
Y_t = A_1 Y_{t-1} + ... + A_p Y_{t-p} + B X_t + epsilon_t
Onde Y_t é o vetor [Preço_Petróleo, Taxa_Câmbio_BRL, Indice_DXY]
"""

def estimar_coeficientes_var(matriz_dados, defasagem=1):
    """
    Estima os coeficientes A_p usando Mínimos Quadrados Ordinários (OLS) multidimensional.
    (Y'Y)^{-1}Y'X
    """
    # Matriz de design para VAR(1)
    y = matriz_dados[defasagem:]
    x = matriz_dados[:-defasagem]
    
    # Adicionando constante (intercepto)
    x_com_intercepto = np.column_stack([np.ones(len(x)), x])
    
    # Equação de Normal de Gauss: Beta = (X^T X)^{-1} X^T Y
    coeficientes = np.linalg.inv(x_com_intercepto.T @ x_com_intercepto) @ x_com_intercepto.T @ y
    return coeficientes

def forecast_var(ultimo_estado, coeficientes, n_periodos=10):
    previsoes = []
    estado_atual = np.append(1, ultimo_estado) # Inclui intercepto
    
    for _ in range(n_periodos):
        proximo = estado_atual @ coeficientes
        previsoes.append(proximo)
        estado_atual = np.append(1, proximo)
        
    return np.array(previsoes)
