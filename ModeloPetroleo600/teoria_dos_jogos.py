import numpy as np

"""
Módulo 27: Teoria dos Jogos e Equilíbrio de Nash em Guerras de Preço
Autor: Luiz Tiago Wilcke

Modelo de Cournot Estocástico com N jogadores.
Pi_i(q_1, ..., q_n) = P(Q) * q_i - C_i(q_i)
Onde Q = sum(q_i)
"""

def encontrar_equilibrio_nash_cournot(custos_marginais, elasticidade_demanda, preco_reserva):
    """
    Calcula as quantidades ótimas Q* para cada produtor.
    Regra de precificação: (P - MC_i) / P = s_i / epsilon
    """
    n = len(custos_marginais)
    # Sistema de equações lineares para quantidades de equilíbrio
    # P(Q) = a - bQ
    a = preco_reserva
    b = 1.0 / elasticidade_demanda
    
    # Matriz A: diagonal 2b, fora b
    matriz_a = np.full((n, n), b)
    np.fill_diagonal(matriz_a, 2 * b)
    
    # Vetor B: a - MC_i
    vetor_b = a - custos_marginais
    
    quantidades_otimas = np.linalg.solve(matriz_a, vetor_b)
    return quantidades_otimas

def payoff_conflito_militar(estrategia_iran, estrategia_eua):
    """
    Matriz de Payoff 2x2:
    Ataque/Diplomacia vs Bloqueio/Livre_Fluxo
    """
    matriz_payoff = np.array([
        [(-100, -100), (50, -200)], # [Guerra, Bloqueio]
        [(-200, 50), (100, 100)]    # [Paz, Fluxo]
    ])
    return matriz_payoff[estrategia_iran, estrategia_eua]
