#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CÓDIGO VULNERÁVEL DE PROPÓSITO — LAB

Login simples com SQLite. A consulta é montada por concatenação de
texto, então qualquer entrada do usuário vira parte do comando SQL.
Use só na sua máquina, com dado fictício. Veja lab/README.md.

Uso: python lab/app.py   ->  http://127.0.0.1:8000
"""
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs

BASE = Path(__file__).resolve().parent
DB = BASE / "lab.db"          # banco local, fica na pasta lab/
PORT = 8000

BANNER = "CÓDIGO VULNERÁVEL DE PROPÓSITO — LAB (não use em produção)"

PAGINA = """<!doctype html>
<html lang="pt-br"><meta charset="utf-8">
<title>Lab - login</title>
<body style="font-family:sans-serif;max-width:32rem;margin:3rem auto">
<div style="background:#ffe0e0;border:2px solid #c00;padding:.75rem;margin-bottom:1.5rem">
<b>{banner}</b>
</div>
<h1>Login (versão vulnerável)</h1>
<form method="post" action="/login">
  <p>Usuário: <input name="usuario"></p>
  <p>Senha: <input name="senha" type="password"></p>
  <p><button type="submit">Entrar</button></p>
</form>
<p><b>Resultado:</b> {resultado}</p>
</body></html>
"""


def criar_banco():
    """Cria a tabela e um usuário fictício se o banco ainda não existir."""
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS usuarios (usuario TEXT, senha TEXT)")
    if con.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0] == 0:
        con.execute("INSERT INTO usuarios VALUES (?, ?)", ("admin", "senha123"))
        con.commit()
    con.close()


def login(usuario, senha):
    """Consulta MONTADA POR CONCATENAÇÃO: o bug está aqui (CWE-89)."""
    con = sqlite3.connect(DB)
    sql = "SELECT usuario FROM usuarios WHERE usuario = '" + usuario + \
          "' AND senha = '" + senha + "'"
    print(f"[lab] SQL executado: {sql}", flush=True)  # mostra o comando no terminal
    try:
        linha = con.execute(sql).fetchone()  # entrada vira parte do comando
    except sqlite3.Error as e:
        con.close()
        return f"erro de SQL: {e}"           # vazar erro também é falha (CWE-209)
    con.close()
    return "logado como " + linha[0] if linha else "usuário ou senha inválidos"


class Handler(BaseHTTPRequestHandler):
    def _responder(self, resultado=""):
        corpo = PAGINA.format(banner=BANNER, resultado=resultado).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        self._responder()

    def do_POST(self):
        tamanho = int(self.headers.get("Content-Length", 0))
        dados = parse_qs(self.rfile.read(tamanho).decode("utf-8"))
        usuario = dados.get("usuario", [""])[0]
        senha = dados.get("senha", [""])[0]
        self._responder(login(usuario, senha))

    def log_message(self, *args):
        pass  # silencia o log padrão do servidor


if __name__ == "__main__":
    criar_banco()
    print(BANNER)
    print(f"banco: {DB}")
    print(f"abrindo em http://127.0.0.1:{PORT} (Ctrl+C para parar)")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
