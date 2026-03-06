import matplotlib.pyplot as plt
import numpy as np
import integrador_principal
import volatilidade_estocastica
import processo_pulo
import modelo_estado_espaco
import decomposicao_wavelet
import previsao_monte_carlo

"""
Módulo de Visualização: Múltiplos Gráficos Estatísticos
Autor: Luiz Tiago Wilcke
"""

def gerar_graficos_resultados():
    print("Gerando visualizações complexas do modelo...")
    
    # 1. Configuração de Estilo
    plt.style.use('bmh')
    fig = plt.figure(figsize=(16, 12))
    
    # Parâmetros Base
    s0 = 80.0
    n_dias = 200
    
    # --- GRÁFICO 1: Trajetórias de Preço (Macro) ---
    ax1 = plt.subplot(2, 2, 1)
    precos_h, _ = volatilidade_estocastica.simulacao_heston(s0, v0=0.06, kappa=1.5, theta=0.05, sigma=0.4, rho=-0.6, n_passos=n_dias)
    precos_m = processo_pulo.processo_pulo_merton(s0, mu=0.02, sigma=0.12, lambda_pulo=3.0, mu_pulo=0.08, delta_pulo=0.04, n_passos=n_dias)
    
    ax1.plot(precos_h, label='Heston (Vol. Estocástica)', color='#1f77b4', linewidth=1.5)
    ax1.plot(precos_m, label='Merton (Choques de Guerra)', color='#d62728', linewidth=2)
    ax1.set_title('Modelo Estocástico: Heston vs Merton', fontsize=12, fontweight='bold')
    ax1.set_ylabel('USD/Barril')
    ax1.legend()

    # --- GRÁFICO 2: Filtro de Kalman (Sinal vs Ruído) ---
    ax2 = plt.subplot(2, 2, 2)
    sinal_real = precos_m
    ruido_medicao = np.random.normal(0, 2.5, n_dias)
    observacoes = sinal_real + ruido_medicao
    estado_estimado = modelo_estado_espaco.filtro_kalman_petroleo(observacoes, 0.5, 5.0)
    
    ax2.scatter(range(n_dias), observacoes, s=5, color='gray', alpha=0.5, label='Observações Ruidosas')
    ax2.plot(estado_estimado, color='orange', linewidth=2, label='Estado Latente (Kalman)')
    ax2.set_title('Espaço de Estado: Filtro de Kalman', fontsize=12, fontweight='bold')
    ax2.legend()

    # --- GRÁFICO 3: Decomposição Wavelet (Haar) ---
    ax3 = plt.subplot(2, 2, 3)
    aprox, det = decomposicao_wavelet.dwt_haar_um_nivel(precos_h)
    eixo_x = np.arange(0, n_dias, 2)
    
    ax3.step(eixo_x, aprox, label='Tendência (Aproximação)', color='green')
    ax3.bar(eixo_x, det, label='Volatilidade (Detalhes)', color='purple', alpha=0.3)
    ax3.set_title('Análise Wavelet: Decomposição Multiescala', fontsize=12, fontweight='bold')
    ax3.legend()

    # --- GRÁFICO 4: Simulação de Monte Carlo (Fan Chart) ---
    ax4 = plt.subplot(2, 2, 4)
    n_sims = 50
    final_paths = []
    for _ in range(n_sims):
        path = processo_pulo.processo_pulo_merton(s0, mu=0.02, sigma=0.15, lambda_pulo=2.5, mu_pulo=0.1, delta_pulo=0.05, n_passos=50)
        ax4.plot(path, color='blue', alpha=0.1)
        final_paths.append(path)
    
    media_path = np.mean(final_paths, axis=0)
    ax4.plot(media_path, color='red', linewidth=2.5, label='Trajetória Média')
    ax4.set_title('Simulação de Monte Carlo (Cenários)', fontsize=12, fontweight='bold')
    ax4.set_xlabel('Projeção (Dias)')
    ax4.legend()

    plt.tight_layout()
    nome_arquivo = 'analise_estatistica_petroleo.png'
    plt.savefig(nome_arquivo, dpi=300)
    print(f"Múltiplos gráficos salvos como: {nome_arquivo}")
    return nome_arquivo

if __name__ == "__main__":
    gerar_graficos_resultados()
