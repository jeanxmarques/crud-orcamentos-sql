"""CRUD de orçamentos com SQLite (mesma lógica SQL do PostgreSQL).
Dados fictícios. Jean Marques — Eng. Software SATC.
"""
import sqlite3

def conectar():
    con = sqlite3.connect("orcamentos.db")
    con.execute("CREATE TABLE IF NOT EXISTS orcamentos (id INTEGER PRIMARY KEY, cliente TEXT, servico TEXT, valor REAL, status TEXT)")
    return con

def criar(con, cliente, servico, valor):
    con.execute("INSERT INTO orcamentos(cliente,servico,valor,status) VALUES(?,?,?,'aberto')", (cliente, servico, valor)); con.commit()

def listar(con):
    return con.execute("SELECT id,cliente,servico,valor,status FROM orcamentos").fetchall()

def atualizar_status(con, id_, status):
    con.execute("UPDATE orcamentos SET status=? WHERE id=?", (status, id_)); con.commit()

def deletar(con, id_):
    con.execute("DELETE FROM orcamentos WHERE id=?", (id_,)); con.commit()

if __name__ == "__main__":
    con = conectar(); criar(con, "Cliente Exemplo", "Quadro elétrico", 4500.0)
    print(listar(con))
