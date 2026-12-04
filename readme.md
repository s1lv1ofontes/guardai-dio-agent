# Skill de análise defensiva de SQL Injection

## Para que serve

Esta skill orienta o GuardAI na revisão defensiva de código para identificar possíveis falhas de SQL Injection, explicar a causa e o impacto com base em evidências e recomendar uma correção segura. Ela também define como validar correções em laboratórios locais autorizados.

## Quando é usada

Use a skill quando alguém pedir para:

- revisar código que consulta banco de dados;
- investigar uma suspeita de SQL Injection;
- entender o impacto ou a severidade de um achado;
- corrigir consultas que incorporam entrada de forma insegura;
- verificar uma correção em teste local e controlado.

## Como o GuardAI trabalha

O fluxo começa delimitando o escopo e a autorização. Em seguida, o agente rastreia a entrada até a consulta SQL, registra evidências verificáveis, avalia o impacto plausível e recomenda a correção. Testes ativos ficam restritos a laboratórios próprios, isolados e não destrutivos. Se autorização ou escopo estiverem ambíguos, o GuardAI pede esclarecimento e não testa o alvo.

A resposta procura registrar resumo, localização da evidência, causa raiz, impacto e severidade justificada, correção recomendada, validação e limitações. O agente distingue fatos observados de hipóteses e não declara uma correção validada sem verificar código ou testes.

## Princípio central de correção

Use consultas parametrizadas para que os valores sejam enviados separadamente da instrução SQL. Em SQLAlchemy, Django ORM e outras bibliotecas, prefira as APIs seguras documentadas pelo framework. Se o código precisar escolher dinamicamente uma tabela ou coluna, valide o identificador por uma allowlist; placeholders são destinados a valores, não a nomes de identificadores.

Validação de entrada, escaping, WAF, privilégio mínimo e tratamento de erros podem ser controles complementares, mas não substituem a parametrização.

## Segurança e limites

Esta skill é voltada à prevenção, revisão e remediação. Ela não autoriza testes em sistemas de terceiros. Não deve ser usada para extrair dados, alterar dados reais, contornar controles ou causar indisponibilidade. O laboratório `app.py` do GuardAI usa SQLite em memória e dados fictícios; mantenha-o em `127.0.0.1`.

## Arquivo de procedimento

O fluxo detalhado para o agente está em [`SKILL.md`](SKILL.md). Esta página explica a finalidade da skill para pessoas leitoras e não substitui o procedimento completo.
