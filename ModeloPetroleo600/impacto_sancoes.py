import numpy as np

"""
Módulo 18: Modelagem de Impacto de Sanções e Restrições Comerciais
Autor: Luiz Tiago Wilcke
"""

def reducao_exportacao_sancoes(capacidade_total, rigor_sancoes, vazamento_mercado_negro):
    """
    Exportação Efetiva = E_cap * (1 - Rigor) + Vazamento
    Rigor de sanções entre 0 e 1.
    """
    exportacao = capacidade_total * (1 - rigor_sancoes) + vazamento_mercado_negro
    return max(exportacao, 0)

def multiplicador_escassez(exportacao_real, demanda_alvo):
    """Fator de pressão de preço por falta de oferta sancionada."""
    razao = demanda_alvo / (exportacao_real + 1e-9)
    return np.sqrt(razao)
