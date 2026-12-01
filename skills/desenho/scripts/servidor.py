#!/usr/bin/env python3
"""Servidor local da prévia: serve a pasta da prévia e grava o que a página exporta.

Uso: servidor.py <pasta_da_previa> <porta> <arquivo_base_de_saida>
POST /salvar/png ou /salvar/svg grava <arquivo_base_de_saida>.png ou .svg
"""
import http.server
import sys
from functools import partial

PASTA, PORTA, BASE = sys.argv[1], int(sys.argv[2]), sys.argv[3]


class Manipulador(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        ext = self.path.rsplit("/", 1)[-1]
        if not self.path.startswith("/salvar/") or ext not in ("png", "svg"):
            self.send_error(404)
            return
        dados = self.rfile.read(int(self.headers["Content-Length"]))
        with open(f"{BASE}.{ext}", "wb") as fh:
            fh.write(dados)
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass


http.server.ThreadingHTTPServer(("127.0.0.1", PORTA), partial(Manipulador, directory=PASTA)).serve_forever()
