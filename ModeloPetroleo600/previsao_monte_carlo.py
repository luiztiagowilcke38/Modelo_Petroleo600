import numpy as np

"""
Módulo 25: Simulação de Monte Carlo com Sequências de Sobol
Autor: Luiz Tiago Wilcke

Uso de Sequências de Baixa Discrepância para convergência O(1/N)
ao invés de O(1/sqrt(N)).
"""

def gerar_sequencia_halton(tamanho, base=2):
    """Gera sequência pseudo-aleatória determinística de Halton."""
    halton = np.zeros(tamanho)
    for i in range(tamanho):
        f = 1
        r = 0
        n = i + 1
        while n > 0:
            f = f / base
            r = r + f * (n % base)
            n = n // base
        halton[i] = r
    return halton

def integracao_monte_carlo_avancada(funcao_valor, n_simulacoes=10000):
    """Estima a esperança matemática E[f(X)] via Quasi-Monte Carlo."""
    u = gerar_sequencia_halton(n_simulacoes, base=2)
    v = gerar_sequencia_halton(n_simulacoes, base=3) # Bidimensional
    
    amostras = np.column_stack([u, v])
    resultados = np.array([funcao_valor(a) for a in amostras])
    
    media = np.mean(resultados)
    erro_padrao = np.std(resultados) / np.sqrt(n_simulacoes)
    return media, erro_padrao
