import numpy as np

"""
Módulo 16: Custo de Seguro Marítimo e Prêmio de Risco de Guerra
Autor: Luiz Tiago Wilcke
"""

def calcular_premio_seguro(valor_carga, probabilidade_sinistro, fator_area_conflito):
    """
    Modelo Atuarial de Prêmio: P = E[L] * (1 + m)
    P = (Valor * Prob * Fator) * (1 + Margem de Segurança)
    """
    margem_seguranca = 0.25
    premio_puro = valor_carga * probabilidade_sinistro * fator_area_conflito
    return premio_puro * (1 + margem_seguranca)

def impacto_custo_tonelada(premio_total, volume_barris):
    """Repasse do custo do seguro para o preço final do barril."""
    return premio_total / volume_barris
