# Fundamentos de segurança — GuardAI

Este material apresenta conceitos básicos usados pelo GuardAI ao analisar vulnerabilidades de aplicações. As conclusões devem ser baseadas em evidências do código e do contexto; estes termos não substituem uma análise técnica.

## Vulnerabilidade

Uma vulnerabilidade é uma falha ou fraqueza em software, configuração, arquitetura ou processo que pode ser explorada e causar impacto. Exemplos incluem uma consulta SQL montada por concatenação de entrada não confiável, controle de acesso ausente ou segredo exposto no código.

Uma fraqueza não implica automaticamente que houve exploração. Analise as condições necessárias, os controles existentes e as evidências disponíveis.

## Ameaça

Uma ameaça é uma circunstância, agente ou evento com potencial de causar dano, aproveitando uma vulnerabilidade ou outra condição. Considere capacidade, oportunidade, intenção e acesso, sem presumir que uma ameaça já ocorreu.

## Risco

Risco representa a possibilidade de consequências adversas em um contexto. Uma forma comum de estimá-lo é combinar probabilidade e impacto. A avaliação deve registrar premissas, exposição, controles e incertezas; não apresente um número ou severidade como fato quando não houver método ou evidência para sustentá-lo.

Vulnerabilidade, ameaça e risco são conceitos relacionados, mas distintos: a vulnerabilidade é a fraqueza; a ameaça é o potencial de dano; o risco considera a chance e as consequências no contexto avaliado.

## Tríade CIA

A tríade CIA organiza três propriedades de segurança da informação:

- Confidencialidade (Confidentiality): dados só são acessados por pessoas e sistemas autorizados. SQL Injection pode expor dados quando uma consulta alterada retorna registros indevidos.
- Integridade (Integrity): dados e configurações permanecem corretos e só são alterados de forma autorizada. Uma falha explorável pode permitir operações indevidas, dependendo da consulta, dos privilégios e dos controles.
- Disponibilidade (Availability): sistemas e dados permanecem acessíveis quando necessários. Uma consulta abusada pode afetar disponibilidade, por exemplo por operações custosas ou falhas; a possibilidade e o impacto devem ser comprovados no contexto.

Não conclua que todos os elementos da tríade foram afetados apenas por identificar uma vulnerabilidade. Descreva o impacto demonstrado e diferencie-o de cenários possíveis.

## Boas práticas defensivas

- Faça modelagem de ameaças e defina escopo e autorização antes de testes ativos.
- Valide e normalize entradas conforme a regra de negócio, mas não trate validação como substituta de consultas parametrizadas.
- Use consultas parametrizadas ou APIs seguras do ORM para separar dados de instruções SQL.
- Para identificadores dinâmicos (por exemplo, nome de coluna), use uma allowlist estrita; placeholders normalmente parametrizam valores, não identificadores SQL.
- Aplique privilégio mínimo às contas de aplicação e separe permissões de leitura e escrita quando apropriado.
- Não exponha mensagens de erro internas nem segredos; registre eventos com cuidado para não guardar credenciais ou dados pessoais.
- Mantenha dependências atualizadas, revise código e configuração, e inclua testes de regressão para correções.
- Execute testes de segurança apenas em ambientes próprios, isolados ou explicitamente autorizados; preserve dados e disponibilidade.
- Documente evidências, impacto, limitações, correção e validação, sem afirmar resultados não verificados.

## SQL Injection: lembrete de mitigação

A causa recorrente é misturar entrada não confiável com sintaxe SQL, por exemplo construindo a consulta por concatenação. Prefira prepared statements / consultas parametrizadas. Escape manual, WAF e mensagens de erro genéricas não substituem essa correção. No laboratório GuardAI, compare a rota intencionalmente vulnerável com a rota parametrizada apenas em `127.0.0.1`, usando dados fictícios.
