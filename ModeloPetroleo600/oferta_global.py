import numpy as np

"""
Módulo 6: Dinâmica de Oferta Global Agregada
Autor: Luiz Tiago Wilcke
"""

def funcao_oferta_petroleo(preco, capacidade_disponivel, custo_extracao):
    """
    Modelo de oferta com custo marginal crescente.
    Q_s(p) = gamma * (p - C_m)^delta
    """
    gamma = 1.5
    delta = 0.8
    if preco > custo_extracao:
        oferta = gamma * (preco - custo_extracao)**delta + capacidade_disponivel
    else:
        oferta = capacidade_disponivel * 0.2 # Produção mínima técnica
    return oferta

def ajuste_oferta_guerra(oferta_base, perdas_infraestrutura):
    """Redução da oferta por danos físicos em poços e refinarias."""
    return oferta_base - perdas_infraestrutura
