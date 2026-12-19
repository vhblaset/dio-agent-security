#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VERSÃO CORRIGIDA DO LAB

Mesma aplicação da lab/app.py, com a consulta parametrizada: a entrada
do usuário vira valor, nunca parte do comando SQL (CWE-89 resolvido).
O restante do comportamento é igual, para dar para comparar.

Uso: python lab/app_fixed.py   ->  http://127.0.0.1:8001
"""
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs

BASE = Path(__file__).resolve().parent
DB = BASE / "lab.db"          # mesmo banco do app.py
PORT = 8001                   # porta diferente para rodar os dois juntos

BANNER = "VERSÃO CORRIGIDA — consulta parametrizada (CWE-89 resolvido)"

PAGINA = """<!doctype html>
<html lang="pt-br"><meta charset="utf-8">
<title>Lab - login (corrigido)</title>
<body style="font-family:sans-serif;max-width:32rem;margin:3rem auto">
<div style="background:#e0ffe0;border:2px solid #080;padding:.75rem;margin-bottom:1.5rem">
<b>{banner}</b>
</div>
<h1>Login (versão corrigida)</h1>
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
    """Consulta PARAMETRIZADA: os '?' recebem valores, nunca comandos."""
    con = sqlite3.connect(DB)
    try:
        # o driver trata a entrada como dado; aspas e comentários não quebram a query
        linha = con.execute(
            "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?",
            (usuario, senha),
        ).fetchone()
    except sqlite3.Error:
        con.close()
        # erro genérico na tela: detalhe interno não vaza para o usuário
        return "erro ao processar o login"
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
        pass


if __name__ == "__main__":
    criar_banco()
    print(BANNER)
    print(f"banco: {DB}")
    print(f"abrindo em http://127.0.0.1:{PORT} (Ctrl+C para parar)")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
