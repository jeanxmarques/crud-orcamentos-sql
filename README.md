# 🧾 CRUD de Orçamentos com Python e SQL

Sistema simples de cadastro de orçamentos com as quatro operações de um **CRUD** — criar, listar, atualizar e deletar — usando **Python** e **SQL** em banco de dados relacional.

Projeto de [Jean Marques](https://github.com/jeanxmarques), engenheiro eletricista (SATC) e estudante de Engenharia de Software, criado para praticar banco de dados com um caso real: orçamentos de serviços elétricos.

## ✨ Funcionalidades

| Operação | Função | SQL |
| --- | --- | --- |
| Criar orçamento | `criar(cliente, descricao, valor)` | `INSERT` |
| Listar orçamentos | `listar()` | `SELECT ... ORDER BY id DESC` |
| Atualizar status | `atualizar_status(id, status)` | `UPDATE` |
| Deletar orçamento | `deletar(id)` | `DELETE` |

- Criação automática da tabela `orcamentos` na primeira execução
- Consultas parametrizadas (`?`), que evitam SQL injection
- Status inicial `aberto` para cada novo orçamento

## 🗄️ Modelo de dados

```sql
CREATE TABLE IF NOT EXISTS orcamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente TEXT NOT NULL,
    descricao TEXT NOT NULL,
    valor REAL NOT NULL,
    status TEXT NOT NULL DEFAULT 'aberto'
);
```

## 🛠️ Tecnologias

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)

- **Python 3** (somente biblioteca padrão, módulo `sqlite3`)
- **SQLite** para rodar localmente sem instalar servidor
- Consultas SQL escritas de forma compatível com **PostgreSQL**, facilitando uma migração futura

## ▶️ Como rodar

```bash
git clone https://github.com/jeanxmarques/crud-orcamentos-sql.git
cd crud-orcamentos-sql
python app.py
```

Na primeira execução, o arquivo `orcamentos.db` é criado automaticamente.

## 💡 Exemplo de uso

Ao rodar `python app.py`, o programa cria a tabela, cadastra um orçamento de exemplo e lista os registros:

```text
[(1, 'Cliente Exemplo', 'Quadro elétrico', 4500.0, 'aberto')]
```

Usando as funções no seu próprio código:

```python
from app import criar_tabela, criar, listar, atualizar_status, deletar

criar_tabela()
criar('Maria Silva', 'Instalação de chuveiro', 850.00)
print(listar())
atualizar_status(1, 'aprovado')
deletar(1)
```

## 🗂️ Estrutura

```text
crud-orcamentos-sql/
├── app.py       # conexão, criação da tabela e operações do CRUD
└── README.md
```

## 📚 O que aprendi

Modelagem de tabela, comandos SQL (`INSERT`, `SELECT`, `UPDATE`, `DELETE`), consultas parametrizadas e organização do código em funções pequenas e reutilizáveis.

## 🔭 Próximos passos

- Migrar a conexão para **PostgreSQL**
- Adicionar busca por cliente e filtro por status
- Criar uma interface (CLI interativa ou web) sobre as funções atuais
- Adicionar testes automatizados

## 📫 Autor

Jean Marques — [GitHub](https://github.com/jeanxmarques) · [LinkedIn](https://www.linkedin.com/in/jeanlmarques/)
