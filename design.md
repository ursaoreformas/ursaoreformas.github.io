# Site Ursão Reparos e Reformas — design (2026-12-02)

## Intenção
Página única que leva o visitante a pedir orçamento pelo WhatsApp. Reaproveita a identidade e os textos das artes de divulgação (Downloads/"Ursão Reparos e Reformas · Materiais de divulgação").

## Objetivos
- Um único chamado à ação: orçamento pelo WhatsApp (botão no topo, fixo no celular e no final).
- Explicar a promessa: "um chamado, um responsável, do orçamento à garantia".
- Carregar rápido no celular.

## Não objetivos
- Sem painel de edição, blog, loja, formulário com backend ou fotos de obras (entram depois).

## Restrições
- Gratuito. Endereço gratuito primeiro; domínio próprio depois.
- Região atendida: toda a Região Metropolitana de São Paulo.
- Número do WhatsApp ainda não existe: fica numa única constante, com o botão apontando para ela.

## Abordagens consideradas
- A. HTML/CSS puro, página única (ESCOLHIDA): leve, simples de manter, publicação gratuita.
- B. CMS (WordPress/Wix): editável por você, porém mais pesado, mensalidade, mais difícil de manter igual às artes.

## Design
- Seções: topo (logo + botão) · promessa · como funciona (4 passos) · para quem é (4 cartões) · serviços · garantia 90 dias / retorno em 48h · chamada final · rodapé.
- Visual: marrom escuro, creme e laranja das artes; fontes semelhantes às artes (títulos pesados, texto Nunito).
- Logo do urso refeito em SVG a partir das artes.
- Textos das artes como estão; `[REGIÃO FOCO]` vira "Grande São Paulo".
- Botão WhatsApp: link wa.me com mensagem pré-pronta ("Oi, Ursão! Quero um orçamento.") — ativo só quando o número for preenchido.
- Publicação: Cloudflare Pages ou GitHub Pages (gratuito, endereço *.pages.dev / *.github.io). Qual dos dois fica a critério do construtor conforme as contas do usuário.

## Fica para o construtor
Fontes exatas, ajustes de espaçamento, SEO básico (título, descrição, Google Meu Negócio depois), meta tags de compartilhamento usando a capa existente.
