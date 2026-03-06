import numpy as np

"""
Módulo 22: Estrutura a Termo de Taxas de Juros (Modelo CIR)
Autor: Luiz Tiago Wilcke

Modelo Cox-Ingersoll-Ross (CIR):
dr_t = a(b - r_t)dt + sigma * sqrt(r_t) dW_t
Garante taxas não negativas e reversão à média.
"""

def simular_taxa_cir(r0, a, b, sigma, tempo_final, n_passos):
    """
    Implementação numérica via esquema de Euler-Maruyama.
    r_t: taxa curta, a: velocidade de reversão, b: média de longo prazo.
    """
    dt = tempo_final / n_passos
    taxas = np.zeros(n_passos)
    taxas[0] = r0
    
    for t in range(1, n_passos):
        dw = np.random.normal(0, np.sqrt(dt))
        # r_{t+1} = r_t + a(b - r_t)dt + sigma*sqrt(r_t)dW
        variacao = a * (b - taxas[t-1]) * dt + sigma * np.sqrt(max(taxas[t-1], 0)) * dw
        taxas[t] = max(taxas[t-1] + variacao, 1e-6)
        
    return taxas

def preco_titulo_zero_cupom(r, t, t_vancimento, a, b, sigma):
    """Fórmula analítica do preço do título no modelo CIR."""
    h = np.sqrt(a**2 + 2*sigma**2)
    exp_ht = np.exp(h * (t_vancimento - t)) - 1
    denominador = 2*h + (a + h) * exp_ht
    
    A = ((2*h*np.exp((a+h)*(t_vancimento-t)/2)) / denominador)**(2*a*b/sigma**2)
    B = (2*exp_ht) / denominador
    
    return A * np.exp(-B * r)
