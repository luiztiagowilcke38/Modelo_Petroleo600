import numpy as np

"""
Módulo 28: Confiabilidade de Infraestrutura Crítica (Distribuição Weibull)
Autor: Luiz Tiago Wilcke

Função de Risco (Hazard Function):
h(t) = (beta / eta) * (t / eta)^(beta - 1)
Onde beta é o fator de forma e eta o fator de escala.
"""

def probabilidade_falha_weibull(t, beta, eta):
    """Função de densidade de probabilidade (PDF) acumulada."""
    f_t = 1 - np.exp(-(t / eta)**beta)
    return f_t

def taxa_risco_infraestrutura(idade_equipamento, intensidade_bombardeio):
    """
    Modifica o parâmetro beta com base na intensidade do conflito.
    beta' = beta * (1 + k * Intensidade)
    """
    beta_base = 2.5 # Desgaste progressivo
    k_impacto = 0.5
    beta_ajustado = beta_base * (1 + k_impacto * intensidade_bombardeio)
    
    eta = 3650 # 10 anos de vida útil nominal em dias
    risco = (beta_ajustado / eta) * (idade_equipamento / eta)**(beta_ajustado - 1)
    return risco

def redundância_sistema(p_falha, n_componentes):
    """Probabilidade de falha do sistema em paralelo: P = p^n"""
    return p_falha**n_componentes
