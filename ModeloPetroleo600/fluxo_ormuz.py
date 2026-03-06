import numpy as np

"""
Módulo 4: Modelagem do Fluxo no Estreito de Ormuz
Autor: Luiz Tiago Wilcke
"""

def probabilidade_bloqueio_ormuz(capacidade_naval_iraniana, presenca_eua):
    """
    Modelo Logit para probabilidade de fechamento do estreito.
    P(y=1) = 1 / (1 + exp(-(beta0 + beta1*X1 + beta2*X2)))
    """
    beta0 = -5.0 # Intercepto base (paz)
    beta1 = 0.8  # Peso da capacidade ofensiva
    beta2 = -0.6 # Peso da dissuasão internacional
    
    logit = beta0 + beta1 * capacidade_naval_iraniana + beta2 * presenca_eua
    probabilidade = 1 / (1 + np.exp(-logit))
    
    return probabilidade

def impacto_fluxo_barris(fluxo_nominal, probabilidade_bloqueio):
    """Queda esperada na oferta global: E[Delta O] = Fluxo * P(Bloqueio)"""
    return fluxo_nominal * probabilidade_bloqueio
