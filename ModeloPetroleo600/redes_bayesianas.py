import numpy as np

"""
Módulo 13: Redes Bayesianas de Causalidade Geopolítica
Autor: Luiz Tiago Wilcke
"""

def inferencia_probabilidade_guerra(evidencia_ataque, evidencia_diplomacia):
    """
    Teorema de Bayes: P(Guerra|Evidência) = [P(Evidência|Guerra) * P(Guerra)] / P(Evidência)
    """
    prob_prior_guerra = 0.3
    # Verossimilhanças (Likelihoods)
    p_ataque_dado_guerra = 0.9
    p_ataque_dado_paz = 0.1
    
    p_evidencia = (p_ataque_dado_guerra * prob_prior_guerra + 
                   p_ataque_dado_paz * (1 - prob_prior_guerra))
    
    prob_posterior = (p_ataque_dado_guerra * prob_prior_guerra) / p_evidencia
    
    # Ajuste de diplomacia (redutor de probabilidade)
    ajuste_diplomatico = 1.0 - (0.5 * evidencia_diplomacia)
    return prob_posterior * ajuste_diplomatico
