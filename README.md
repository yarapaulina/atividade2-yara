# Atividade 2 - Python + Bancos de dados

O Objetivo dessa atividade é conseguir executar queries SQL, usando relacionamentos E processar o resultado.

O Aluno deve resolver a parte da execução da query via Python. As dependências já estão definidas, e os containers também.

O PGAdmin foi disponibilizado, com usuário e senha, conforme está no projeto.

*A entrega da atividade será abrir um pull request para o repositório com o resultado pedido* 

## Tarefa 1

Preparar a query e o resultset, gerando um arquivo .html com a tabela. A query que quero é:

Quais os clientes que ainda não fizeram pedido? Quero os listados. `ER.png` tem os relacionamentos.

## Dicas

### Terminal no container *app*

```bash
docker compose exec app /bin/bash
```

### Diretorio

`workspace` está com volume bind para o container `app`.

### BD

O banco de dados é inicializado automaticamente na primeira vez

### Aplicação

o dunder init em app `__init__.py` dá uma dica de quais funções precisarão ser implementadas

