# Controle Financeiro

Aplicação de terminal em Python para registrar receitas e despesas.
Os lançamentos são armazenados em SQLite e continuam disponíveis
depois que o programa é fechado.

## Funcionalidades

- Registrar receitas e despesas com descrição e valor.
- Consultar o total de receitas, o total de despesas e o saldo.
- Ver o extrato com o ID de cada lançamento.
- Excluir um lançamento pelo ID, com confirmação.

## Tecnologias

- Python 3
- SQLite, via módulo `sqlite3`
- `Decimal` para os cálculos com valores monetários

## Como executar

Abra o terminal na pasta do projeto e rode:

```powershell
python main.py
```

O programa cria o arquivo `financeiro.db` na primeira execução.
As dependências fazem parte da biblioteca padrão do Python.

## Exemplo de uso

1. Escolha `1` e registre uma receita de `150` com a descrição `Freelance`.
2. Escolha `2` e registre uma despesa de `45,90` com a descrição `Mercado`.
3. Escolha `3` para consultar o saldo. Em um banco novo, ele será `R$ 104,10`.
4. Escolha `4` para ver os lançamentos e seus IDs.
5. Saia com `0`, execute novamente e consulte o extrato para conferir
   se os lançamentos continuam salvos.