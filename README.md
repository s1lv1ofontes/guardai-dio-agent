# GuardAI — especialização defensiva do DIO Agent

GuardAI é uma especialização do DIO Agent para estudo de AppSec e análise defensiva de SQL Injection. O foco foi escolhido para ensinar a reconhecer a causa da falha e aplicar uma mitigação segura, usando um laboratório local que contrasta uma consulta vulnerável com outra parametrizada. Todos os exemplos usam dados fictícios e devem permanecer em `127.0.0.1`.

## Requisitos

- Python 3 instalado.
- Nenhum pacote adicional é necessário.

## Executar

Na raiz do projeto, rode:

```text
python app.py
```

Acesse `http://127.0.0.1:8000/`. Para encerrar, pressione `Ctrl+C` no terminal. Os dados são recriados em memória a cada inicialização, portanto não são persistidos.

Este laboratório é intencionalmente vulnerável em uma rota. Mantenha-o em `127.0.0.1`; não o exponha à rede e não o conecte a dados reais.

## Rotas

`GET /`

Mostra uma mensagem de orientação para o laboratório.

`GET /vulnerable?id=1`

Consulta os dados pela função `lookup_vulnerable`. Ela concatena o valor recebido à instrução SQL, permitindo que a entrada altere a consulta. Esta rota existe somente para demonstrar a falha em uma base SQLite temporária com três registros fictícios.

Demonstração controlada:

```text
http://127.0.0.1:8000/vulnerable?id=0%20OR%201%3D1--
```

A consulta vulnerável retorna os registros de demonstração porque a entrada é interpretada como parte da sintaxe SQL.

`GET /safe?id=1`

Consulta os dados pela função `lookup_safe`, que usa um placeholder (`?`) e passa o valor separadamente como parâmetro. A entrada é tratada como dado, não como código SQL.

Use a mesma demonstração apenas para comparar o comportamento:

```text
http://127.0.0.1:8000/safe?id=0%20OR%201%3D1--
```

Na rota segura, essa entrada não deve retornar registros.

As respostas das rotas de consulta são JSON. Um parâmetro `id` numérico simples, como `id=1`, permite comparar a busca legítima nas duas rotas.

## Causa e mitigação

A vulnerabilidade aparece quando dados controlados pelo usuário são incorporados diretamente à string SQL. Isso mistura dados e instruções e pode permitir que a entrada mude o significado da consulta.

A correção demonstrada em `lookup_safe` é usar uma consulta parametrizada:

```python
db.execute(
    "SELECT id, username, role FROM users WHERE id = ?",
    (user_id,),
)
```

O driver envia o valor como parâmetro separado, em vez de interpretá-lo como SQL. Em aplicações reais:

- Prefira consultas parametrizadas ou as APIs seguras do ORM.
- Não use concatenação, interpolação ou escaping manual como substituto da parametrização.
- Placeholders parametrizam valores, não nomes de tabelas ou colunas. Para identificadores dinâmicos, use uma allowlist fixa.
- Use uma conta de banco com privilégio mínimo e mensagens de erro que não exponham detalhes internos como proteções adicionais.
- Adicione testes de regressão para verificar entradas tratadas como dados e preservar o comportamento esperado.

## Melhoria escolhida e por quê

A melhoria escolhida foi adicionar uma especialização defensiva e guiada por contexto para SQL Injection: uma persona, uma base de conhecimento de segurança, uma skill com processo de análise e um laboratório comparativo. SQLi foi escolhido porque a causa e a mitigação podem ser demonstradas de forma concreta: `app.py` contrapõe concatenação insegura com consulta parametrizada, sem acessar serviços externos ou dados reais.

## Como rodar com Hermes

1. Instale Hermes e configure um provedor seguindo a [documentação oficial para Windows nativo](https://hermes-agent.nousresearch.com/docs/user-guide/windows-native) ou a documentação do seu sistema.
2. Abra PowerShell ou outro terminal na raiz do projeto, onde está `AGENTS.md`.
3. Opcionalmente, verifique a instalação com `hermes doctor`; depois inicie a conversa com:

```text
hermes
```

O `AGENTS.md` descreve a persona, as regras do projeto e o caminho da skill. Peça, por exemplo: “Analise `app.py` com a skill de SQL Injection, compare as rotas vulnerável e segura e explique a mitigação”. Para iniciar somente o laboratório web, em outro terminal execute `python app.py` e abra `http://127.0.0.1:8000/`. Iniciar Hermes não inicia o servidor do laboratório.

## Arquivos criados e alterados

Criados nesta especialização:

- `agent/knowledge/security-basics.md`: vulnerabilidade, ameaça, risco, tríade CIA e boas práticas.
- `skills/sql-injection/readme.md`: apresentação da skill para pessoas leitoras.

Alterados nesta especialização:

- `AGENTS.md`: referências à base de conhecimento e tabela de skills com `sql-injection`.
- `README.md`: descrição da especialização, motivação, execução no Hermes e arquivos do projeto.

Arquivos que compõem o projeto:

- `agent/persona.md`: identidade, tom e limites do GuardAI.
- `skills/sql-injection/SKILL.md`: procedimento de análise defensiva.
- `app.py`: laboratório local com SQLite em memória e dados fictícios.
- `.gitignore`: ignora cache e bytecode do Python, entre outros arquivos locais.

## Segurança e escopo

Use as demonstrações somente neste laboratório local ou em sistemas para os quais haja autorização explícita. Não use a rota vulnerável contra sistemas de terceiros. A rota vulnerável é código de demonstração e não deve ser reutilizada em produção.

