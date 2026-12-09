# Frequência Empresarial: site

Página de vendas da imersão Frequência Empresarial (Átila Siqueira e Michael Dias).

- Domínio oficial: https://www.frequenciaempresarial.com.br (arquivo `CNAME`)
- Hospedagem: GitHub Pages, conta `estudiowone-ux`, branch `main`, pasta raiz. Push na `main` publica sozinho.
- Stack: HTML, CSS e JS estáticos. GSAP 3.12.5, ScrollTrigger e Lenis 1.1.13 via CDN (versões fixas).

## Onde mexer

- Textos e seções: `index.html`. Estilos: `styles.css`. Interações: `main.js`.
- WhatsApp: `WA_NUMBER` em `main.js` (5511942429283). Cada botão tem a própria mensagem em `data-wa-text`.
- Edição, data e local: objeto `EDICAO` em `main.js` (aparece no card de preço).
- Preço: `index.html` (hero, card de investimento, barra móvel, FAQ e JSON-LD) e `tools/build_og.py`.
- Programação: seção `#programacao` do `index.html` (fonte: grade aprovada em 08/12/2026, `Evento/build_grade_pptx.py`).
- Termos, privacidade e 404: `tools/build_legal.py` gera os três arquivos.
- Imagens: `tools/build_assets.py` (lê os originais no PC do estúdio) e `tools/build_og.py`.
- SEO: `<head>` do `index.html`, `robots.txt`, `sitemap.xml` (atualizar `lastmod`).

## Glossário

- Usar: mentoring, método, diagnóstico, plano, MBI (Mentoring Business Intelligence), Business Advisor.
- Nunca usar: coach/coaching, vibração, gatilho, quântico, esotérico, energia (místico), despertar, prosperidade, 7 dígitos, resultado garantido, CBI, módulo.
- Números do Átila: 13 anos, +4.000 horas, +100 mil pessoas, +300 empresas.
