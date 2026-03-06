import numpy as np
from scipy.optimize import minimize

"""
Módulo 26: Regressão Quantílica para Valor em Risco (VaR)
Autor: Luiz Tiago Wilcke

Minimização da função Check (Loss Function):
rho_tau(u) = u * (tau - I(u < 0))
Onde tau é o quantil desejado (ex: 0.05 para 95% de confiança).
"""

def funcao_check(residuos, tau):
    """Função de custo para regressão quantílica."""
    return np.where(residuos >= 0, tau * residuos, (tau - 1) * residuos)

def estimar_regressao_quantilica(x, y, tau):
    """
    Encontra o vetor de parâmetros beta que minimiza a soma das perdas quantílicas.
    min sum(rho_tau(y_i - x_i * beta))
    """
    def objetivo(beta):
        previsao = x @ beta
        residuos = y - previsao
        return np.sum(funcao_check(residuos, tau))
    
    n_vars = x.shape[1]
    beta_inicial = np.zeros(n_vars)
    resultado = minimize(objetivo, beta_inicial, method='Nelder-Mead')
    
    return resultado.x

def calcular_var_estatistico(precos, confianca=0.95):
    """Calcula o Value at Risk (VaR) via regressão quantílica histórica."""
    retornos = np.diff(np.log(precos))
    x = np.ones((len(retornos), 1))
    tau = 1 - confianca
    beta = estimar_regressao_quantilica(x, retornos, tau)
    return np.exp(beta[0]) - 1 # VaR em termos percentuais
