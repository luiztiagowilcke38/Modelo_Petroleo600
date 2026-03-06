import numpy as np

"""
Módulo 9: Elasticidade-Preço Cruzada e Derivadas Parciais
Autor: Luiz Tiago Wilcke
"""

def derivar_sensibilidade_preco(funcao_demanda, preco_atual, perturbacao=1e-5):
    """
    Calcula a sensibilidade pontual via diferença finita.
    dD/dP = (D(P+h) - D(P-h)) / 2h
    """
    d_mais = funcao_demanda(preco_atual + perturbacao)
    d_menos = funcao_demanda(preco_atual - perturbacao)
    derivada = (d_mais - d_menos) / (2 * perturbacao)
    return derivada

def elasticidade_arco(p1, p2, q1, q2):
    """Calcula a elasticidade médio-arco."""
    if (p1 + p2) == 0 or (q1 + q2) == 0: return 0
    ep = ((q2 - q1) / (q1 + q2)) / ((p2 - p1) / (p1 + p2))
    return ep
