import numpy as np

"""
Módulo 8: Estoques Comerciais e Custo de Carregamento (Cost of Carry)
Autor: Luiz Tiago Wilcke
"""

def calcular_custo_carregamento(preco_spot, taxa_juros, custo_armazenagem, conveniencia_yield):
    """
    Modelo No-Arbitrage: F = S * exp((r + u - y) * T)
    F: Preço Futuro, S: Spot, r: juros, u: custo_armazenagem, y: conveniencia
    """
    tempo = 1.0 # 1 ano
    custo_total = (taxa_juros + custo_armazenagem - conveniencia_yield) * tempo
    preco_futuro_teorico = preco_spot * np.exp(custo_total)
    return preco_futuro_teorico

def variacao_estoque_estrategico(consumo_diario, dias_reserva):
    """Cálculo do volume necessário para reservas estratégicas (SPR)."""
    return consumo_diario * dias_reserva
