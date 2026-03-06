import numpy as np

"""
Módulo 19: Perfil de Produção e Extração do Irã
Autor: Luiz Tiago Wilcke
"""

def curva_declinio_producao(prod_inicial, taxa_declinio, tempo_meses):
    """
    Modelo de Arps para declínio hiperbólico de poços.
    q(t) = q_i / (1 + b * D_i * t)^(1/b)
    """
    b = 0.5 # Coeficiente hiperbólico
    producao = prod_inicial / (1 + b * taxa_declinio * tempo_meses)**(1/b)
    return producao

def queima_de_gas_flare(volume_associado):
    """Estimativa de eficiência energética e desperdício."""
    taxa_flare = 0.12
    return volume_associado * taxa_flare
