---
name: Ordem de Serviço
colors:
  paper: '#f3f2ee'
  surface: '#ffffff'
  surface-muted: '#eae8e1'
  line: '#dcdacf'
  ink: '#1b1b18'
  ink-dim: '#63615a'
  ink-faint: '#9a978c'
  stamp: '#b6392f'
  stamp-dim: '#f6e7e4'
  stamp-deep: '#8f2c25'
  stamp-light: '#de6152'
  carbon: '#eef0fb'
  success: '#1f9d55'
  error: '#b6392f'
typography:
  display-mobile:
    fontFamily: IBM Plex Sans Condensed
    fontSize: 34px
    fontWeight: '700'
    lineHeight: '1.12'
    letterSpacing: -0.015em
  display-lg:
    fontFamily: IBM Plex Sans Condensed
    fontSize: 78px
    fontWeight: '700'
    lineHeight: '1.03'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: IBM Plex Sans Condensed
    fontSize: 36px
    fontWeight: '600'
    lineHeight: '1.15'
    letterSpacing: -0.015em
  headline-md:
    fontFamily: IBM Plex Sans Condensed
    fontSize: 22px
    fontWeight: '500'
    lineHeight: '1.45'
  headline-sm:
    fontFamily: IBM Plex Sans Condensed
    fontSize: 18px
    fontWeight: '600'
    lineHeight: '1.4'
  body-lg:
    fontFamily: IBM Plex Sans
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.65'
  body-md:
    fontFamily: IBM Plex Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.65'
  body-sm:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.6'
  eyebrow:
    fontFamily: IBM Plex Mono
    fontSize: 11.5px
    fontWeight: '500'
    lineHeight: '1'
    letterSpacing: 0.1em
  caption:
    fontFamily: IBM Plex Mono
    fontSize: 12.5px
    fontWeight: '400'
    lineHeight: '1.4'
  data-md:
    fontFamily: IBM Plex Mono
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1'
  data-lg:
    fontFamily: IBM Plex Mono
    fontSize: 42px
    fontWeight: '700'
    lineHeight: '1'
rounded:
  sm: 4px
  DEFAULT: 6px
  md: 8px
  lg: 10px
  xl: 14px
  full: 9999px
spacing:
  base: 8px
  xs: 4px
  sm: 12px
  md: 24px
  lg: 40px
  xl: 64px
  gutter: 24px
  margin-desktop: 48px
  margin-mobile: 16px
---

## Brand & Style

O sistema visual é **"Ordem de Serviço"**: a página se apresenta com a mesma linguagem visual dos sistemas que o Leandro constrói — ordens de serviço, talões, registros tabulares. Em vez de imitar o visual genérico de landing page de SaaS (fundo claro + acento violeta único + sans neutra, que é o "default de IA" atual), a página assume a identidade do próprio produto: ela É uma ordem de serviço, preenchida para o visitante.

A personalidade é **direta e concreta**: sem glow decorativo, sem ícone-dentro-de-quadrado-colorido (padrão genérico de card de feature), sem selo "disponível" piscando feito indicador de SaaS. Estrutura e numeração vêm de itens reais de formulário (campos, itens de checklist, número de OS), nunca decoração vazia.

## Signature

A marca é o logo **lop.system** (`paginas/static/paginas/img/marca/`, arquivos originais em `Desktop\LOPSYSTEM`). O elemento de assinatura vem dele: a **barra laranja inclinada** do símbolo `</>`. Na página ela aparece como `.barra` (filete laranja girado 16°, mesmo ângulo do logo) antes de cada título de seção e na faixa de sistemas do hero, e como `/01 /02 /03` (`.marcador-passo`) no "Como funciona". Os rótulos em CAIXA ALTA mono acima de cada título saíram: repetidos em todas as seções, eram o padrão "rótulo + título + subtítulo" de página gerada.

## Colors

Paleta tirada do logo:

- **ink `#0F1B2D`:** azul-marinho do logo. Fundo do masthead, do CTA central e do rodapé; texto principal. `ink-soft` é o hover dos botões escuros.
- **marca `#E8560A`:** laranja do logo. Botão principal **com texto `ink`** (4,75:1) — texto branco no laranja daria 3,64:1 e reprova. Também é o laranja de elementos gráficos (barra, estrelas, aspas) e de texto sobre fundo escuro (4,75:1 no `ink`). `marca-claro` é o hover.
- **stamp `#B84206`:** laranja escurecido, só para **texto e links sobre fundo claro** (4,99:1 no `paper`). `stamp-deep` é o hover. Regra: laranja sobre claro é `stamp`; laranja sobre escuro ou como gráfico é `marca`.
- **paper / surface / surface-muted / line:** neutros levemente frios, para combinar com o azul-marinho.
- **ink-dim `#5A6473`:** texto secundário (5,05:1 até no `surface-muted`). `ink-faint` só para elemento decorativo, reprova como texto.
- **error `#B42318`:** separado do laranja, para erro não parecer marca.

## Typography

Três papéis, todos ligados ao mundo do formulário/ficha técnica:

- **IBM Plex Sans Condensed (600/700):** Headlines e títulos de seção. **Não existe fonte de display separada** — o sistema inteiro é uma superfamília só. A fórmula "display característica + corpo neutro" é justamente o que todo template faz; usar três pesos de uma família lê como decisão, não como escolha de catálogo. Trocou a Space Grotesk em 2026-09-06, que tinha virado o novo default de site gerado (a v4 a escolheu para fugir do Inter, e caiu no default seguinte).
- **IBM Plex Sans (400/500/600):** Corpo de texto, labels de navegação, botões.
- **IBM Plex Mono:** Uso funcional, não decorativo — número da OS, indicadores (`tabular-nums`), preços, datas, e todos os eyebrows (uppercase, `letter-spacing: 0.1em`). É o único lugar com fonte monoespaçada; **deliberadamente não é o protagonista da página** (lição da v1, que usou mono+console e leu como "futurista" pra este cliente) — aqui é só rótulo de campo e dado tabular.

## Layout & Signature Components

- **Cartão de OS (hero):** ver seção Signature acima.
- **Diferenciais / Ferramentas:** grade com bordas finas (não cards com sombra) e tag `Nº 01/02/03/04` em mono — item de lista/formulário, não ícone-em-quadrado-colorido.
- **Textura do hero:** grid de pontos muito sutil (`hero-texture`, 8% opacidade) simulando papel milimetrado — atmosfera, não decoração.

## Ícones

Nenhuma biblioteca de ícones. Os 9 glifos da página (`chat`, `mail`, `menu`, `close`, `arrow`, `check`, `plus`, `phone`, `pin`) são um sprite `<symbol>` inline no topo do `<body>`, desenhados em traço de 1.75 sobre grade de 24 — um conjunto coerente, referenciado por `<use href="#i-…">`. Material Symbols do Google saiu em 2026-09-06: ícone de sistema do Google é assinatura de template, e a fonte variável inteira era baixada para desenhar 8 símbolos. Por isso os indicadores do bloco de confiança perderam o ícone (`Indicador.icone` vem do banco, não dá para inlinear valor dinâmico) e ganharam um filete `stamp` à esquerda; o campo continua existindo.

## Shapes & Elevation

Cantos retos: 4px em cards e molduras, 6px em botões. Sombra baixa (`shadow-sm/md`) só na moldura de janela do hero e no card do formulário. **Card não levanta no hover** e imagem não dá zoom — `hover:shadow-lg` + `-translate-y` + `scale-105` é o micro-comportamento padrão de template; aqui o hover só muda a cor da borda.

**Não há animação de entrada ao rolar** (saiu em 2026-12-08). O conteúdo está visível desde o início.

## Arquitetura da página

A ordem das seções segue o padrão institucional brasileiro de prestador de serviço (referência: mpiinformatica.com), não o padrão de landing page de SaaS:

1. **Barra de utilidades** — faixa `ink` no topo com região, WhatsApp e e-mail sempre visíveis.
2. **Header** — `sticky`, abaixo da barra de utilidades (a barra rola para fora, o header fixa).
3. **Hero** — faixa `ink` escura de ponta a ponta, largura cheia: eyebrow, headline de 78px, subtítulo, dois CTAs e a faixa de setores atendidos. **Sem imagem.** Barra de utilidades + header + hero formam um bloco escuro contínuo, como uma capa; o print de sistema que ocupava a coluna direita foi removido em 2026-09-06 a pedido do cliente.
4. **Bloco de confiança** — faixa clara (`surface-muted`). O título ocupa a largura toda; **abaixo dele** o grid de duas colunas, com "Como funciona" (3 passos numerados, hairline entre eles) à esquerda e o texto de quem constrói à direita, mais a base geográfica ancorada no rodapé da coluna (`mt-auto`). O título ficou fora do grid de propósito: assim as duas colunas começam na mesma linha por construção, sem depender de recuo fixo que quebraria se o título mudasse de número de linhas. Os passos entraram em 2026-09-06 porque a coluna esquerda ficava vazia sob o título — e porque a página tinha perdido, junto com o cartão de OS, a única parte que explicava como o trabalho funciona. Sem números — os indicadores saíram em 2026-09-06 porque diziam "100% Dados precisos" e "40% Redução de Custos", que não são verificáveis e produzem o efeito oposto ao pretendido. O model `Indicador` continua no banco, sem uso no front.
5. **Sistemas** — portfólio vindo do model `Projeto`, em **lista com hairlines** (print recortado na tela do sistema à esquerda, texto no meio, "Perguntar sobre este sistema" à direita), não em grade de 3 cards.
5b. **O que muda no dia a dia** — faixa `surface-muted` em linhas com hairline: setor | "Antes" | "Com o sistema" (marcadores com a barra laranja). Texto em `MUDANCAS_POR_SETOR` (`paginas/conteudo.py`). Regra: só funções que existem nos sistemas, em linguagem de dono de empresa. Substituiu "Últimas entregas" (2026-12-08).
6. **Stack · Diferenciais · FAQ** — a stack é uma ficha técnica agrupada (`regroup` por `Tecnologia.grupo`: Linguagens / Aplicação e dados / Infraestrutura), em linhas com hairline, sem ícone. Ícone de sistema genérico em lista de tecnologia lê como template; o nome escrito basta.
7. **CTA central** — faixa `ink` com botão laranja e telefone.
8. **Contato** — formulário + dados diretos.
9. **Rodapé institucional** — quatro colunas (logo/redes, navegação, sistemas em uso, contato) + barra de copyright "© lop.system · Leandro Lopes".
10. **Botão flutuante de WhatsApp** — círculo no mobile, com rótulo a partir de `sm`.

O ritmo agora é: masthead escuro (utilidades + header + hero) → confiança clara → sistemas → stack → diferenciais → FAQ → CTA em `stamp` → contato → rodapé escuro. As duas faixas escuras funcionam como capa e contracapa. A faixa `stamp` do CTA central existe para quebrar o ritmo: sem elas a página encadeava seções claras sem separação.

**Endereços dos sistemas:** o cliente proibiu citar os links dos sistemas (2026-12-08), em toda a página.

A seção de três pilares com imagem (padrão do MPI) foi testada e **removida em 2026-09-06**: o cliente leu a grade de três cards com imagem no topo como o próprio padrão genérico que queríamos evitar, e considerou o conteúdo redundante. Os três nomes de serviço sobrevivem na coluna "Soluções" do rodapé.

## Prova social

O site não usa foto do desenvolvedor nem depoimentos. Os prints do portfólio são exibidos coloridos (o `grayscale` anterior escondia o produto e, sem hover, nunca saía do cinza no mobile). O card **não** mostra a stack do projeto: o cliente-alvo não decide por tecnologia, e a stack já tem sua própria seção. O campo `Projeto.stack` continua preenchido no admin, sem uso no front. A credibilidade vem de prints reais dos sistemas entregues (em `paginas/static/paginas/img/`), dos setores atendidos e dos dados institucionais no rodapé — não de números abstratos ou selos.

## Entrega e desempenho

- **Tailwind é compilado, não CDN.** Fonte em `backend/tailwind/` (`input.css` + `tailwind.config.js`); `npm run build` gera `paginas/static/paginas/css/app.css` (~27 KB), que é **commitado** — o servidor não precisa de Node. O `cdn.tailwindcss.com` saiu em 2026-09-06: eram ~120 KB de JS compilando CSS no navegador, com flash de conteúdo sem estilo. **Ao mudar classes no template, rodar `npm run build` de novo**, senão a classe nova não existe no CSS.
- **Uma única requisição de fonte** (IBM Plex, três cortes). O CSS customizado que ficava em `<style>` inline vive agora no `input.css`.
- **Imagens de portfólio** são reduzidas a 1400px de largura: `Projeto.save()` trata os uploads novos e `manage.py otimizar_imagens` trata os antigos (sem `--aplicar` só simula).
- **Dados estruturados**: JSON-LD de `ProfessionalService` e `FAQPage` gerados em `paginas/conteudo.py`. O FAQ da página e o JSON-LD saem da **mesma constante** (`PERGUNTAS_FREQUENTES`), então não têm como divergir.
- `robots.txt` e `sitemap.xml` são views. O `robots.txt` **não** cita a URL do admin — ele é público, e listar lá anularia a obscuridade da rota.

## Histórico de versões

1. **v1 — Painel de Operação:** console técnico, grafite + âmbar, JetBrains Mono. Rejeitado: "muito futurista".
2. **v2 — Boutique de Operações:** tinta escura + dourado + Fraunces serifada, editorial/premium. Aprovado inicialmente, depois reavaliado como não "moderno".
3. **v3 — Sinal Limpo:** clean minimalista claro, inspirado em Linear/Vercel/Stripe, acento violeta único. Rejeitado (2026-08-26): "muito com cara de IA" — é literalmente o visual-padrão que ferramentas de IA produzem pra "site profissional moderno".
4. **v4 — Ordem de Serviço:** identidade ancorada no próprio produto do cliente (sistemas de ordem de serviço/talão), não em referência de SaaS genérico. Vermelho de carimbo como acento único, Space Grotesk + IBM Plex Sans/Mono, cartão de OS como assinatura central do hero.
5. **v4.1 — Ordem de Serviço, arquitetura institucional:** mesma paleta e tipografia da v4, mas a página foi reorganizada na arquitetura de site institucional (barra de utilidades, pilares com imagem, bloco de confiança, CTA central, rodapé multi-coluna, WhatsApp flutuante). O cartão de OS fictício (`Nº 2026/047`) saiu do hero e deu lugar a um print real de sistema: o diagnóstico foi que a página lia como "gerada" por falta de evidência concreta, não por escolha de estilo.
6. **v5 — lop.system (atual, 2026-12-08):** a página passa a usar a marca do logo (azul-marinho + laranja, símbolo `</>`) no lugar de "Leandro — Dev.", com "por Leandro Lopes" ao lado do logo. Feito para tirar a "cara de IA": barra laranja do logo como assinatura, sem rótulos em caixa alta repetidos, sem palavra colorida no H1, sem animação de rolagem, portfólio em lista, faixa "No ar hoje" com os sistemas em uso no hero. A seção "Últimas entregas" chegou a entrar e foi retirada no mesmo dia a pedido do cliente. Ícone de aba e imagem de prévia (OG) refeitos com o logo.
