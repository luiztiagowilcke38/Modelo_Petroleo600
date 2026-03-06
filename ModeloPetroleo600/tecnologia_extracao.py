import numpy as np

"""
Módulo 32: Tecnologia de Extração e Curvas de Aprendizado Estocásticas
Autor: Luiz Tiago Wilcke

Modelo de Wright Estocástico:
C_n = C_1 * n^(-b) * exp(epsilon_n)
Onde n é a produção acumulada e epsilon é o ruído tecnológico.
"""

def custo_unitario_tecnologico(producao_acumulada, custo_inicial, taxa_aprendizado):
    """
    C_n = C_1 * n^{-log2(1 - r)}
    r: progresso tecnológico (ex: 0.2 para 20% de queda a cada dobra).
    """
    b = -np.log2(1 - taxa_aprendizado)
    ruido = np.random.normal(0, 0.05) # Volatilidade da inovação
    custo = custo_inicial * (producao_acumulada**(-b)) * np.exp(ruido)
    return custo

def retorno_investimento_tecnico(capex, opex_reduzido, vida_util):
    """Calcula o Valor Presente Líquido (VPL) de novas tecnologias de refino."""
    taxa = 0.10
    fluxos = np.full(vida_util, opex_reduzido)
    periodos = np.arange(1, vida_util + 1)
    vpl = np.sum(fluxos / (1 + taxa)**periodos) - capex
    return vpl
