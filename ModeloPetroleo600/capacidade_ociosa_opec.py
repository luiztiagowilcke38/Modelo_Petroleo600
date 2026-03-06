import numpy as np

"""
Módulo 20: Capacidade Ociosa da OPEC e Resposta Estratégica
Autor: Luiz Tiago Wilcke
"""

def tempo_reativacao_poco(capacidade_ociosa, urgencia_mercado):
    """
    Modelo de resposta temporal (Lead Time).
    T = T_max * exp(-k * urgencia)
    """
    t_max = 180 # dias para 100% da capacidade
    k = 0.05
    dias_para_ativar = t_max * np.exp(-k * urgencia_mercado)
    return dias_para_ativar

def producao_compensatoria(necessidade_mercado, limite_politico):
    """Decisão da Arábia Saudita/OPEC+ de cobrir o gap iraniano."""
    compensacao = min(necessidade_mercado, limite_politico)
    return compensacao
