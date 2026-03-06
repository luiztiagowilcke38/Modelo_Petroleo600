# Projeto: Modelo Estatístico Avançado do Preço do Petróleo (Guerra do Irã 2026)

Este projeto implementa um modelo estatístico de alta complexidade para prever e analisar o comportamento dos preços do petróleo no contexto do conflito entre Irã, EUA e Israel iniciado em fevereiro de 2026.

**Autor:** Luiz Tiago Wilcke
**Data:** Março de 2026

## Estrutura do Projeto (40 Módulos)

O modelo é composto por 40 módulos interdependentes que utilizam equações diferenciais estocásticas, inferência bayesiana, teoria dos jogos e filtros de estado-espaço.

### Módulos Implementados:

1.  `constantes.py`: Definição de constantes físicas e econômicas globais.
2.  `dados_historicos.py`: Processamento de séries temporais históricas.
3.  `indice_conflito.py`: Quantificação da escalada militar usando processos de contagem.
4.  `fluxo_ormuz.py`: Modelagem hidrodinâmica e logística do Estreito de Ormuz.
5.  `risco_geopolitico.py`: Estimativa de prêmio de risco via GARCH(1,1).
6.  `oferta_global.py`: Dinâmica de produção agregada.
7.  `demanda_global.py`: Modelagem de consumo e elasticidade-renda.
8.  `estoques_comerciais.py`: Níveis de inventário e custo de carregamento.
9.  `elasticidade_preco.py`: Derivadas parciais da função de demanda.
10. `volatilidade_estocastica.py`: Implementação do modelo de Heston.
11. `processo_pulo.py`: Processos de Poisson para choques abruptos.
12. `modelo_estado_espaco.py`: Filtro de Kalman para variáveis latentes.
13. `redes_bayesianas.py`: Redes de causalidade probabilística.
14. `copula_dependencia.py`: Dependência de cauda via Cópulas de Clayton/Gumbel.
15. `analise_sentimento.py`: Vetorização de notícias de guerra.
16. `custo_seguro_maritimo.py`: Cálculo de prêmios de risco de guerra.
17. `logistica_petroleiros.py`: Otimização de rotas alternativas.
18. `impacto_sancoes.py`: Modelagem de restrições comerciais.
19. `producao_iraniana.py`: Perfil de extração e capacidade de refino do Irã.
20. `capacidade_ociosa_opec.py`: Resposta estratégica de produtores alternos.
21. `macro_cambio.py`: Correlação com o par USD/BRL e DXY.
22. `taxas_juros.py`: Impacto do custo de capital no investimento em CAPEX.
23. `inflacao_global.py`: Modelo de repasse (pass-through).
24. `transicao_energetica.py`: Taxa de substituição por renováveis.
25. `previsao_monte_carlo.py`: Simulações de trajetória de preços.
26. `regressao_quantilica.py`: Valor em Risco (VaR) e Expected Shortfall (ES).
27. `teoria_dos_jogos.py`: Equilíbrio de Nash entre potências regionais.
28. `infraestrutura_critica.py`: Probabilidade de danos físicos a refinarias.
29. `arbitragem_brent_wti.py`: Dinâmica de spreads regionais.
30. `derivativos_hedging.py`: Influência de contratos futuros no preço spot.
31. `clima_vulnerabilidade.py`: Interferências meteorológicas sazonais.
32. `tecnologia_extracao.py`: Curvas de aprendizado e custos marginais.
33. `decomposicao_wavelet.py`: Análise multiescala de frequências de preço.
34. `causalidade_granger.py`: Testes de precedência temporal.
35. `modelagem_varejo.py`: Impacto no preço de combustíveis ao consumidor.
36. `geometria_referencial.py`: Mapping geográfico de fluxos de energia.
37. `sistemas_dinamicos.py`: Atratores caóticos e estabilidade estrutural.
38. `otimizacao_portfolio.py`: Alocação estratégica de reservas (SPR).
39. `validacao_modelo.py`: Testes de estresse e backtesting.
40. `integrador_principal.py`: Ponto de entrada para execução do modelo.

## Como Executar

Cada módulo pode ser testado individualmente. O `integrador_principal.py` consolida os outputs para gerar a previsão final.

```bash
python3 integrador_principal.py
```

---
**Autor:** Luiz Tiago Wilcke
**Licença:** Uso Restrito (Modelo de Pesquisa Acadêmica)
