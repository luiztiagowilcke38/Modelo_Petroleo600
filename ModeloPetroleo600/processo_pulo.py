import numpy as np

"""
Módulo 11: Processos de Pulo de Poisson para Choques de Guerra
Autor: Luiz Tiago Wilcke
"""

def processo_pulo_merton(s0, mu, sigma, lambda_pulo, mu_pulo, delta_pulo, n_passos=252):
    """
    Modelo de Merton (1976): dS/S = mu*dt + sigma*dW + d(sum(Y_i - 1))
    Y_i segue uma distribuição Log-Normal.
    """
    dt = 1.0 / n_passos
    precos = np.zeros(n_passos)
    precos[0] = s0
    
    for t in range(1, n_passos):
        # Componente de difusão (Browniano)
        z = np.random.normal(0, 1)
        # Componente de pulo (Poisson)
        n_pulos = np.random.poisson(lambda_pulo * dt)
        pulo_total = 0
        if n_pulos > 0:
            for _ in range(n_pulos):
                y_i = np.random.normal(mu_pulo, delta_pulo)
                pulo_total += (np.exp(y_i) - 1)
        
        precos[t] = precos[t-1] * (1 + mu * dt + sigma * np.sqrt(dt) * z + pulo_total)
        
    return precos
