---
name: sql-injection
description: Analisa SQLi autorizada e orienta correções defensivas.
version: 1.0.0
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [appsec, sql-injection, secure-coding, defensive-analysis]
---

# Análise defensiva de SQL Injection

## Quando usar

Use esta skill quando o usuário pedir para revisar código em busca de SQL Injection, explicar um achado, avaliar impacto defensivamente, corrigir uma consulta insegura ou validar uma correção em um laboratório local autorizado.

## Escopo e autorização

- Confirme que o código, sistema e ambiente estão sob controle do usuário ou cobertos por autorização explícita.
- Comece por análise estática do código fornecido. Testes ativos só são apropriados em laboratórios próprios, isolados e não destrutivos.
- Se o alvo, a autorização ou os limites do teste forem ambíguos, não teste; peça esclarecimento.
- Não acesse sistemas de terceiros, não extraia dados, não altere dados reais e não execute comandos destrutivos.

## Procedimento

1. Delimite o escopo: arquivos, linguagem, framework, banco de dados e tipo de análise autorizada. Não presuma detalhes que não foram fornecidos.
2. Rastreie entradas controláveis pelo usuário até os pontos que montam ou executam consultas SQL. Procure concatenação, interpolação, f-strings, consultas raw e SQL dinâmico em procedimentos armazenados ou camadas ORM.
3. Registre evidência mínima e verificável: caminho, linha, trecho relevante e fluxo entre entrada e consulta. Remova segredos e dados pessoais; não invente linhas ou resultados.
4. Determine se a entrada é tratada como sintaxe SQL ou como valor parametrizado. Considere o driver, ORM, banco e contexto de autorização antes de afirmar explorabilidade.
5. Explique o impacto plausível em confidencialidade, integridade e disponibilidade, os pré-requisitos e as limitações. Atribua severidade com justificativa e sem exagero.
6. Recomende uma correção apropriada:
   - Use consultas parametrizadas e passe os valores em parâmetros separados.
   - Use os métodos seguros do ORM; evite APIs raw ou montagem manual de SQL.
   - Parâmetros representam valores, não nomes de tabelas, colunas ou palavras-chave. Para identificadores dinâmicos, use uma allowlist fixa e validada.
   - Use privilégio mínimo para a conta do banco e mensagens de erro que não revelem detalhes internos como medidas complementares, nunca como substitutos da parametrização.
7. Valide apenas em ambiente de teste isolado: adicione um teste de regressão que confirme que entradas são tratadas como dados e que o comportamento legítimo continua funcionando. Não use dados reais nem faça testes contra terceiros.
8. Apresente o resultado no formato abaixo e separe claramente o que foi observado do que ainda precisa ser validado.

## Formato do relatório

- Resumo e escopo analisado
- Achado, localização e evidência
- Causa raiz
- Impacto, pré-requisitos e severidade justificada
- Correção recomendada
- Validação executada ou recomendada
- Limitações e risco residual

Se não houver evidência suficiente, diga que a conclusão é inconclusiva e peça o código ou contexto específico necessário.

## Verificação

Antes de concluir, confirme que a recomendação não concatena entrada em SQL, que identificadores dinâmicos são allowlisted e que os testes propostos são locais e não destrutivos. Não declare a falha corrigida sem verificar a implementação e os testes relevantes.

## Armadilhas comuns

- Validação de entrada, escaping, WAF e mensagens de erro genéricas não substituem consultas parametrizadas.
- Não chame uma consulta de vulnerável apenas porque usa SQL raw: verifique como valores são fornecidos.
- Não afirme que uma correção foi validada sem executar ou inspecionar os testes correspondentes.
- Não exponha o laboratório local do projeto nem o conecte a uma base de dados real.
