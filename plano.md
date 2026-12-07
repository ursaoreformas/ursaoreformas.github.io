# Site Ursão Reparos e Reformas Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Página única do Ursão que leva o visitante a pedir orçamento pelo WhatsApp, pronta para publicar de graça.

**Architecture:** HTML + CSS puros, sem build e sem framework. Um `<script>` mínimo lê a constante `WHATSAPP_NUMERO` e monta os links `wa.me`. Um script de verificação em Python confere o conteúdo e os links.

**Tech Stack:** HTML5, CSS3, JS vanilla, Python 3 (só para a verificação), Cloudflare Pages ou GitHub Pages para publicar.

**Spec:** `design.md` (mesma pasta).

## Global Constraints

- Região atendida, em todo o texto: "Grande São Paulo" (nunca `[REGIÃO FOCO]`).
- Número do WhatsApp só na constante `WHATSAPP_NUMERO` em `site/js/zap.js`. Vazia = botões em modo "em breve", sem link quebrado.
- Mensagem pré-pronta: `Oi, Ursão! Quero um orçamento.`
- Cores das artes: marrom `#3B2418`, creme `#F7EBDD`, laranja `#E8722A` (conferir por amostragem nas artes).
- Textos das artes como estão (promessa, 4 passos, 4 cartões, serviços, garantia 90 dias, retorno em até 48 horas).
- Sem fotos de obras, backend, formulário ou cookies/analytics.
- Fontes: Nunito para texto; título pesado em grotesca (Archivo ou similar). Ambas hospedadas junto, sem Google Fonts remoto.
- Nada é publicado sem aprovação do Lucas, que cria a conta no serviço.

## Review Focus

- Número vazio: botões não podem apontar para `wa.me/` quebrado; mostram "WhatsApp em breve".
- Número com formato errado (espaços, `+`, parênteses): `zap.js` deve normalizar para só dígitos e aceitar o prefixo 55.
- Celular pequeno (360 px): sem rolagem horizontal; botão fixo não cobre o conteúdo final.
- Acentos e `ã/ç` corretos em título, meta e mensagem do link (URL-encoded).
- Compartilhar o link no WhatsApp: imagem e título da prévia aparecem (og tags).

---

## Estrutura de arquivos (pasta `site/`)

- `index.html`: conteúdo e seções.
- `css/style.css`: visual e responsivo.
- `js/zap.js`: monta os links do WhatsApp.
- `img/logo-ursao.svg`, `img/favicon.svg`, `img/og.png` (a capa 1024×576 existente).
- `fonts/`: Nunito e fonte do título (arquivos woff2).
- `verificar.py`: checagens automáticas.

### Task 1: Identidade (logo, favicon, imagem de compartilhamento, fontes)

**Files:**
- Create: `site/img/logo-ursao.svg`, `site/img/favicon.svg`, `site/img/og.png`, `site/fonts/*.woff2`

**Interfaces:**
- Produces: caminhos acima, usados por `index.html` e `style.css` (`font-family: "Nunito"` e `"Titulo"`).

- [ ] **Step 1:** Redesenhar o urso-casa em SVG (viewBox 0 0 100 100) a partir de `Foto de perfil` e `Capa` do zip em `scratchpad/ursao/`; `favicon.svg` é só o urso, `logo-ursao.svg` é urso + "Ursão" + "REPAROS E REFORMAS".
- [ ] **Step 2:** Copiar a capa 1024×576 para `img/og.png`.
- [ ] **Step 3:** Baixar Nunito e a fonte de título (licença OFL) como woff2 para `fonts/`.
- [ ] **Step 4:** Abrir o SVG no navegador e comparar com a arte; Expected: mesmas formas e cores.

### Task 2: Página (HTML + CSS), mobile primeiro

**Files:**
- Create: `site/index.html`, `site/css/style.css`

**Interfaces:**
- Consumes: Task 1 (imagens e fontes).
- Produces: elementos com `data-zap` em todo botão de WhatsApp (topo, fixo no celular, final), consumidos por Task 3.

- [ ] **Step 1:** `index.html` com `<title>Ursão · Reparos e Reformas na Grande São Paulo</title>`, meta description, tags og e `lang="pt-BR"`, e as seções do design na ordem: topo, promessa, como funciona (4 passos), para quem é (4 cartões), serviços, garantia, chamada final, rodapé. Textos copiados das artes.
- [ ] **Step 2:** `style.css` com as cores da Global Constraints, tipografia pesada nos títulos, layout em uma coluna que passa a duas colunas nos cartões a partir de 768 px, botão fixo no rodapé só abaixo de 768 px, com `padding-bottom` no `body` para não cobrir o final.
- [ ] **Step 3:** Abrir em 360 px e em 1280 px (resize do navegador); Expected: sem rolagem horizontal, textos legíveis, visual igual ao das artes.

### Task 3: Links do WhatsApp (`zap.js`) com verificação

**Files:**
- Create: `site/js/zap.js`, `site/verificar.py`

**Interfaces:**
- Produces: `const WHATSAPP_NUMERO = ""` e `function montarLink(numero: string): string | null` (devolve `https://wa.me/55XXXXXXXXXXX?text=Oi%2C%20Ur...` ou `null` se não houver 10 a 13 dígitos). Para cada `[data-zap]`: com link, define `href`; sem link, esconde o `href` e troca o texto por "WhatsApp em breve".

- [ ] **Step 1: Write the failing test.** `verificar.py` (roda com `python3 verificar.py`) checa: `index.html` não contém `[REGIÃO FOCO]` nem `[WHATSAPP]`; contém "Grande São Paulo", "90 dias", "48 horas"; tem 3 ou mais `data-zap`; `zap.js` contém `Oi, Ursão! Quero um orçamento.` URL-encoded; todos os caminhos de `src`/`href`/`url()` locais existem.
- [ ] **Step 2:** Rodar `python3 verificar.py`. Expected: FAIL antes do `zap.js`.
- [ ] **Step 3:** Implementar `montarLink` normalizando para dígitos (remove `+`, espaços, parênteses e traços) e prefixando `55` se faltar; e o laço sobre `[data-zap]`.
- [ ] **Step 4:** Rodar `python3 verificar.py`. Expected: PASS.
- [ ] **Step 5:** No console do navegador, testar `montarLink("")` = `null`, `montarLink("(11) 91234-5678")` = link com `5511912345678`.

### Task 4: Revisão final e publicação (depende do Lucas)

**Files:** nenhum novo.

- [ ] **Step 1:** Mostrar a página ao Lucas (preview local) e ajustar o que ele pedir.
- [ ] **Step 2:** Rodar `python3 verificar.py` de novo. Expected: PASS.
- [ ] **Step 3:** Lucas escolhe Cloudflare Pages ou GitHub Pages e cria a conta; o Claude só envia os arquivos com o OK dele na hora. Resultado: endereço `*.pages.dev` ou `*.github.io` funcionando.
- [ ] **Step 4:** Abrir o endereço público no celular e testar a prévia do link no WhatsApp.
- [ ] **Step 5 (depois):** Quando houver número, preencher `WHATSAPP_NUMERO`, rodar a verificação e republicar.
