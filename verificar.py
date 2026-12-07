#!/usr/bin/env python3
"""Checagens do site do Ursão. Rode: python3 verificar.py"""
import re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
erros = []

def checar(cond, msg):
    if not cond:
        erros.append(msg)

html_p, js_p, css_p = RAIZ / "index.html", RAIZ / "js/zap.js", RAIZ / "css/style.css"
for p in (html_p, js_p, css_p):
    checar(p.exists(), f"falta {p.relative_to(RAIZ)}")

if not erros:
    html, js, css = (p.read_text(encoding="utf-8") for p in (html_p, js_p, css_p))
    for proibido in ("[REGIÃO FOCO]", "[WHATSAPP]"):
        checar(proibido not in html, f"sobrou {proibido} no HTML")
    for obrigatorio in ("Grande São Paulo", "90 dias", "48 horas", "lang=\"pt-BR\"", "og:image"):
        checar(obrigatorio in html, f"falta '{obrigatorio}' no HTML")
    checar(len(re.findall(r"data-zap", html)) >= 3, "menos de 3 botões data-zap")
    checar("Oi, Ursão! Quero um orçamento." in js, "mensagem do WhatsApp ausente no zap.js")
    checar(re.search(r'WHATSAPP_NUMERO\s*=', js) is not None, "constante WHATSAPP_NUMERO ausente")
    # caminhos locais existem
    refs = re.findall(r'(?:src|href)="([^"#:]+)"', html) + re.findall(r'url\(["\']?([^)"\':]+)', css)
    for r in refs:
        base = RAIZ / "css" if r.startswith("../") else RAIZ
        if r.startswith("fonts/") or r.endswith(".woff2"):
            continue  # fontes: opcionais (fallback no CSS)
        checar((base / r).resolve().exists(), f"caminho inexistente: {r}")

if erros:
    print("FALHOU:")
    for e in erros:
        print(" -", e)
    sys.exit(1)
print("OK: todas as checagens passaram")
