import numpy as np

"""
Módulo 17: Otimização de Rotas de Petroleiros (Logística Reversa)
Autor: Luiz Tiago Wilcke
"""

def otimizar_rota_alternativa(distancia_ormuz, distancia_cabo_boa_esperanca, custo_combustivel):
    """
    Minimiza C = Distancia * Custo_Unitario + Penalidade_Tempo
    Se Ormuz está bloqueado, a rota via Cabo da Boa Esperança é ativada.
    """
    custo_ormuz = distancia_ormuz * custo_combustivel + 0 # Sem risco
    custo_cabo = distancia_cabo_boa_esperanca * custo_combustivel + 500000 # Penalidade tempo
    
    decisao = "Ormuz" if custo_ormuz < custo_cabo else "Cabo Boa Esperanca"
    return decisao, min(custo_ormuz, custo_cabo)

def tempo_atraso_logistico(v_navio, nova_distancia):
    return nova_distancia / v_navio
