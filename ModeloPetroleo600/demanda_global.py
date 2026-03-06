import numpy as np

"""
Módulo 7: Modelagem de Demanda Global e Elasticidade-Renda
Autor: Luiz Tiago Wilcke
"""

def funcao_demanda_agregada(preco, pib_global, subsidio_governamental):
    """
    Q_d = alpha * P^(-epsilon_p) * Y^(epsilon_y) + S
    epsilon_p: elasticidade-preço
    epsilon_y: elasticidade-renda
    """
    alpha = 100.0
    epsilon_p = 0.05 # Demanda inelástica a curto prazo
    epsilon_y = 1.2  # Sensível ao crescimento econômico
    
    demanda = alpha * (preco**(-epsilon_p)) * (pib_global**epsilon_y) + subsidio_governamental
    return demanda

def efeito_substituicao_energetica(preco_alternativas, demanda_base):
    """Reduz a demanda base se o preço das renováveis for competitivo."""
    proporcao_troca = 0.001 * preco_alternativas
    return demanda_base * (1 - proporcao_troca)
