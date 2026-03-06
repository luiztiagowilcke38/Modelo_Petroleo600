import numpy as np

"""
Módulo 1: Constantes Globais e Parâmetros de Calibração
Autor: Luiz Tiago Wilcke
"""

# Constantes de Conversão e Referência
BARRIS_POR_TONELADA = 7.33
DENSIDADE_API_BRENT = 38.3
VALOR_CALORIFICO_MEDIO = 42.0  # MJ/kg

# Parâmetros de Escala para o Modelo de Guerra
FATOR_CHOQUE_IRAN = 1.25  # Multiplicador de estresse geopolítico
TAXA_DESCONTO_ANUAL = 0.045 # r_f (taxa livre de risco)
CONSTANTE_DE_PLANCK_ECONOMICA = 1e-6 # Escala de ruído quântico-estatístico

def obter_taxa_neutra():
    """Retorna a taxa de juros neutra estimada para 2026."""
    return TAXA_DESCONTO_ANUAL
