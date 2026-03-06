import numpy as np

"""
Módulo 35: Modelagem de Varejo e Transmissão Assimétrica (Rockets & Feathers)
Autor: Luiz Tiago Wilcke

Modelo: Delta P_v = alpha + sum(beta_i^+ * Delta P_s^+) + sum(beta_i^- * Delta P_s^-)
Preços sobem como foguetes e caem como penas.
"""

def simular_preco_varejo_assimetrico(precos_spot):
    """
    Aplica uma lógica onde aumentos no spot são repassados 
    mais rápido que reduções.
    """
    p_varejo = np.zeros(len(precos_spot))
    p_varejo[0] = precos_spot[0] * 1.5 # Margem inicial
    
    for t in range(1, len(precos_spot)):
        delta_spot = precos_spot[t] - precos_spot[t-1]
        if delta_spot > 0:
            sensibilidade = 0.9 # Repasse rápido
        else:
            sensibilidade = 0.3 # Repasse lento
            
        p_varejo[t] = p_varejo[t-1] + sensibilidade * delta_spot
        
    return p_varejo

def margem_refino_crack_spread(cotacao_diesel, cotacao_gasolina, cotacao_brent):
    """Proxy 3-2-1 Crack Spread: (2*Gas + 1*Diesel - 3*Brent) / 3"""
    spread = (2 * cotacao_gasolina + cotacao_diesel - 3 * cotacao_brent) / 3
    return spread
