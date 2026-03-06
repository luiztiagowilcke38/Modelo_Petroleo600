import numpy as np

"""
Módulo 39: Validação do Modelo e Testes de Estresse
Autor: Luiz Tiago Wilcke

Estatística de Diebold-Mariano (DM):
DM = d_barra / sqrt(V(d_barra) / T)
Onde d_t é a diferença entre os erros de previsão (Loss Differential).
"""

def metricas_erro(real, previsto):
    """Calcula RMSE, MAE e MAPE."""
    rmse = np.sqrt(np.mean((real - previsto)**2))
    mae = np.mean(np.abs(real - previsto))
    mape = np.mean(np.abs((real - previsto) / real)) * 100
    return {'RMSE': rmse, 'MAE': mae, 'MAPE': mape}

def teste_diebold_mariano(erro1, erro2):
    """Compara se um modelo é significativamente melhor que outro."""
    d = erro1**2 - erro2**2
    d_barra = np.mean(d)
    variancia_d = np.var(d) / len(d)
    
    estatistica_dm = d_barra / np.sqrt(variancia_d + 1e-9)
    return estatistica_dm

def stress_test_black_swan(serie, multiplicador_choque=5):
    """Aplica choque de cauda para testar robustez."""
    choque = np.std(serie) * multiplicador_choque
    return serie + choque
