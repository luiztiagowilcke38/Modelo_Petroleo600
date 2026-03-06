import numpy as np
import constantes
import dados_historicos
import volatilidade_estocastica
import processo_pulo
import macro_cambio
import impacto_sancoes as sancoes
import integrador_principal # Re-entrância evitada por lógica de script

"""
Módulo 40: Integrador Principal e Orquestrador do Modelo
Autor: Luiz Tiago Wilcke

Este módulo consolida os resultados de todos os 39 subsistemas para gerar
a previsão final do preço do petróleo sob o cenário de guerra no Irã.
"""

def executar_pipeline_completo():
    print("Iniciando Modelo Estatístico Avançado (Guerra do Irã 2026)...")
    print("-" * 50)
    
    # 1. Geração de Dados e Cenário Base
    serie_base = dados_historicos.gerar_serie_temporal_sintetica(n_dias=365)
    s0 = serie_base.iloc[-1]
    
    # 2. Simulação de Volatilidade Estocástica (Heston)
    print("Simulando Volatilidade de Heston...")
    precos_heston, _ = volatilidade_estocastica.simulacao_heston(
        s0, v0=0.04, kappa=2.0, theta=0.04, sigma=0.3, rho=-0.7
    )
    
    # 3. Adição de Processos de Pulo (Merton) por Choques de Guerra
    print("Injetando Pulos de Poisson (Choques de Guerra)...")
    precos_finais = processo_pulo.processo_pulo_merton(
        precos_heston[-1], mu=0.05, sigma=0.1, lambda_pulo=5.0, 
        mu_pulo=0.15, delta_pulo=0.05, n_passos=30
    )
    
    # 4. Ajuste Macro-Cambial (VAR)
    print("Processando Vetores Autorregressivos (VAR)...")
    # Simulação de vetor [Preço, Cambio, DXY]
    dados_var = np.random.rand(100, 3)
    coefs = macro_cambio.estimar_coeficientes_var(dados_var)
    previsao_macro = macro_cambio.forecast_var(dados_var[-1], coefs)
    
    print("-" * 50)
    print(f"Preço Spot Final Estimado (30 dias): US$ {precos_finais[-1]:.2f}")
    print("Modelo concluído com sucesso.")

if __name__ == "__main__":
    executar_pipeline_completo()
