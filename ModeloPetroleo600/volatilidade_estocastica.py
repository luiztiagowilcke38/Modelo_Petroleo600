import numpy as np

"""
Módulo 10: Modelo de Volatilidade Estocástica de Heston
Autor: Luiz Tiago Wilcke
"""

def simulacao_heston(s0, v0, kappa, theta, sigma, rho, n_passos=252):
    """
    dS_t = mu * S_t * dt + sqrt(v_t) * S_t * dW1_t
    dv_t = kappa * (theta - v_t) * dt + sigma * sqrt(v_t) * dW2_t
    dW1*dW2 = rho * dt
    """
    dt = 1.0 / n_passos
    precos = np.zeros(n_passos)
    variancias = np.zeros(n_passos)
    
    precos[0] = s0
    variancias[0] = v0
    
    # Matriz de correlação de Cholesky
    correlacao = np.array([[1.0, rho], [rho, 1.0]])
    cholesky = np.linalg.cholesky(correlacao)
    
    for t in range(1, n_passos):
        ruido = np.random.normal(0, 1, 2)
        correlacionado = cholesky @ ruido
        
        # Volatilidade (processo CIR)
        variancias[t] = max(variancias[t-1] + kappa * (theta - variancias[t-1]) * dt + 
                            sigma * np.sqrt(abs(variancias[t-1]) * dt) * correlacionado[1], 1e-9)
        
        # Preço (Movimento Browniano Geometrico com Vol Estocástica)
        precos[t] = precos[t-1] * np.exp((-0.5 * variancias[t-1]) * dt + 
                                         np.sqrt(variancias[t-1] * dt) * correlacionado[0])
        
    return precos, variancias
