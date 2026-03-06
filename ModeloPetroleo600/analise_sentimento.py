import numpy as np

"""
Módulo 15: Análise de Sentimento e Vetorização de Notícias
Autor: Luiz Tiago Wilcke
"""

def vetorizar_noticia_conflito(texto_noticia):
    """
    Simula a transformação de texto em um escalar de 'sentimento bélico'.
    S = sum(w_i * freq_i)
    """
    palavras_chave = {
        'ataque': 0.8, 'missil': 0.9, 'diplomacia': -0.5, 
        'acordo': -0.7, 'bloqueio': 0.75, 'nuclear': 0.95
    }
    texto = texto_noticia.lower()
    score = 0
    for palavra, peso in palavras_chave.items():
        if palavra in texto:
            score += peso
    
    return np.tanh(score) # Normaliza entre -1 e 1

def media_movel_sentimento(vetor_scores, janela=5):
    return np.convolve(vetor_scores, np.ones(janela)/janela, mode='valid')
