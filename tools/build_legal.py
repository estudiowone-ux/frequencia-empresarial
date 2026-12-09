"""Gera termos.html, privacidade.html e 404.html (mesmo visual da página principal)."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WA = "5511942429283"
UPD = "9 de dezembro de 2026"

HEAD = """<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  {canon}
  <meta name="theme-color" content="#0A222E">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/svg+xml" href="/assets/fe-icon.svg">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@600;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@500&display=swap">
  <link rel="stylesheet" href="/legal.css">
</head>
"""
TOP = """<body>
  <header class="top"><a href="/" aria-label="Frequência Empresarial, início"><img src="/assets/logo-creme-480.webp" alt="Frequência Empresarial" width="140" height="46"></a><a class="back" href="/">← Voltar ao site</a></header>
"""
FOOT = """  <footer class="foot"><span>© 2026 Frequência Empresarial</span><nav><a href="/">Início</a><a href="/termos">Termos de uso</a><a href="/privacidade">Privacidade</a></nav></footer>
</body>
</html>
"""


def doc(name, title, desc, h1, intro, sections, box):
    body = [f'  <main class="doc">\n    <p class="eyebrow">Legal</p>\n    <h1>{h1}</h1>\n    <p class="updated">Última atualização: {UPD}</p>\n    {intro}']
    for i, (t, html) in enumerate(sections, 1):
        body.append(f'    <h2><span>{i:02d}</span>{t}</h2>\n    {html}')
    body.append(f'    <div class="box"><p>{box}</p></div>\n  </main>\n')
    canon = f'<link rel="canonical" href="https://www.frequenciaempresarial.com.br/{name}">'
    with open(os.path.join(HERE, f"{name}.html"), "w", encoding="utf-8") as f:
        f.write(HEAD.format(title=title, desc=desc, canon=canon) + TOP + "\n".join(body) + FOOT)


wa = f'<a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp (11) 94242-9283</a>'

doc("privacidade", "Política de Privacidade | Frequência Empresarial",
    "Como a Frequência Empresarial trata os dados de quem visita o site e fala com a equipe pelo WhatsApp, conforme a LGPD (Lei nº 13.709/2018).",
    "Política de Privacidade",
    "<p>Esta Política explica como são tratados os dados pessoais de quem visita o site da Frequência Empresarial (o “Site”), conforme a Lei Geral de Proteção de Dados Pessoais, a LGPD (Lei nº 13.709/2018).</p>\n    <p><strong>Resumo:</strong> o Site não tem formulário, não cria conta, não usa cookies próprios nem ferramentas de rastreamento. O contato acontece pelo WhatsApp, só quando você decide clicar.</p>",
    [("Quem é o controlador", f"<p>A Frequência Empresarial é uma realização de Átila Siqueira e Michael Dias, responsáveis pelo tratamento dos dados. Para qualquer assunto sobre privacidade, fale pelo {wa}.</p>"),
     ("Quais dados são tratados", "<ul><li><strong>Dados técnicos de navegação:</strong> endereço IP, tipo de navegador e páginas acessadas, registrados automaticamente pela hospedagem e pelos serviços do item 4 para entregar e proteger as páginas.</li><li><strong>Dados que você envia pelo WhatsApp:</strong> nome, telefone e o conteúdo da conversa, usados para responder, confirmar a inscrição e enviar as informações do evento.</li><li><strong>Pré-diagnóstico:</strong> as notas que você marca são calculadas só no seu navegador. Nada é salvo nem enviado a servidor. Elas só saem do seu aparelho se você clicar em “Enviar meu resultado”, que abre o WhatsApp com a mensagem pronta, e você ainda decide se envia.</li><li><strong>Dados da inscrição:</strong> nome, empresa, contato e dados de pagamento informados no atendimento e na plataforma de pagamento, usados para emitir a inscrição e cumprir obrigações legais.</li></ul>"),
     ("Para que usamos e com qual base legal", "<ul><li>Responder mensagens e realizar a inscrição: execução de contrato e procedimentos preliminares a pedido do titular (art. 7º, V, LGPD).</li><li>Emitir documentos fiscais e cumprir obrigações legais (art. 7º, II, LGPD).</li><li>Manter o Site funcionando com segurança: legítimo interesse (art. 7º, IX, LGPD).</li></ul><p>Não vendemos, alugamos nem compartilhamos seus dados para fins de publicidade.</p>"),
     ("Serviços de terceiros", "<p>O Site carrega recursos de terceiros, que podem receber dados técnicos de navegação conforme as políticas de cada um:</p><ul><li>GitHub Pages (hospedagem), GitHub, Inc.</li><li>Google Fonts (tipografia), Google LLC.</li><li>jsDelivr (bibliotecas de animação).</li><li>WhatsApp (atendimento), WhatsApp LLC / Meta.</li><li>Plataforma de pagamento indicada no atendimento, com política própria.</li></ul>"),
     ("Cookies", "<p>O Site não usa cookies próprios, pixels de anúncio ou ferramentas de análise. Serviços de terceiros podem usar mecanismos técnicos próprios, conforme suas políticas.</p>"),
     ("Por quanto tempo guardamos", "<p>Conversas e dados de inscrição ficam guardados pelo tempo necessário ao atendimento, ao evento e às obrigações legais e fiscais. Você pode pedir a exclusão do que não for obrigatório manter.</p>"),
     ("Seus direitos", "<p>Pela LGPD (art. 18), você pode pedir a qualquer momento:</p><ul><li>confirmação de que tratamos seus dados e acesso a eles;</li><li>correção de dados incompletos ou desatualizados;</li><li>anonimização, bloqueio ou eliminação de dados desnecessários;</li><li>portabilidade e informação sobre compartilhamentos;</li><li>revogação do consentimento.</li></ul><p>Basta pedir pelo WhatsApp. Você também pode recorrer à Autoridade Nacional de Proteção de Dados (ANPD).</p>"),
     ("Segurança", "<p>O Site é servido com conexão criptografada (HTTPS) e não guarda dados pessoais em banco de dados próprio.</p>"),
     ("Alterações", "<p>Esta Política pode ser atualizada. A data no topo indica a versão em vigor.</p>")],
    f"Dúvidas sobre privacidade? Fale com a equipe pelo {wa}.")

doc("termos", "Termos de Uso | Frequência Empresarial",
    "Termos de uso do site da Frequência Empresarial: inscrição no evento, pagamento, cancelamento, propriedade intelectual e responsabilidades.",
    "Termos de Uso",
    "<p>Bem-vindo ao site da Frequência Empresarial (o “Site”), realização de Átila Siqueira e Michael Dias. Ao navegar pelo Site, você concorda com estes Termos.</p>",
    [("Sobre o Site", "<p>O Site apresenta a Frequência Empresarial, o seu método, a programação do evento e as condições de inscrição. A inscrição é concluída pelo atendimento no WhatsApp e pela plataforma de pagamento indicada; nenhuma compra é finalizada diretamente no Site.</p>"),
     ("Inscrição e pagamento", "<ul><li>O valor da inscrição é o publicado no Site na data do atendimento, por pessoa.</li><li>A vaga é confirmada após a aprovação do pagamento. As vagas são limitadas por edição.</li><li>Data, local e horários da edição são confirmados no atendimento antes do pagamento. A programação publicada é de referência e pode ter ajustes de ordem e horário no dia.</li></ul>"),
     ("Cancelamento e reembolso", "<p>Você pode desistir da inscrição em até 7 dias da compra, com reembolso integral, conforme o art. 49 do Código de Defesa do Consumidor. As condições de cancelamento, transferência e reembolso depois desse prazo são informadas no atendimento, antes do pagamento. Se a edição for cancelada ou adiada pela organização, você pode escolher entre o reembolso integral e a vaga na nova data.</p>"),
     ("Resultados", "<p>A Frequência Empresarial é mentoring com diagnóstico, ferramentas e plano. Números e experiências apresentados refletem trabalhos anteriores. O resultado depende de cada empresa, do seu mercado e da aplicação do plano: não há garantia de resultado específico. O conteúdo não substitui orientação contábil, jurídica ou financeira individual.</p>"),
     ("Pré-diagnóstico", "<p>O pré-diagnóstico é uma autoavaliação simplificada com as notas que você mesmo marca. O resultado é indicativo e é processado só no seu navegador (veja a Política de Privacidade).</p>"),
     ("Propriedade intelectual", "<p>Textos, fotos, marcas, logotipos (incluindo Frequência Empresarial, o símbolo FE e o método MBI, Mentoring Business Intelligence), ferramentas, materiais do evento e o layout do Site são protegidos por lei. É proibido copiar, reproduzir ou usar esse material para fins comerciais sem autorização por escrito.</p>"),
     ("Imagem no evento", "<p>O evento pode ser fotografado e filmado para registro e divulgação. Quem não quiser aparecer pode avisar a equipe no credenciamento.</p>"),
     ("Uso adequado", "<p>Ao usar o Site, você concorda em não prejudicar o seu funcionamento, não extrair conteúdo de forma automatizada para fins comerciais e não usar o canal de contato para spam.</p>"),
     ("Disponibilidade", "<p>Trabalhamos para manter o Site no ar e atualizado, mas ele pode passar por instabilidades ou conter imprecisões pontuais. Nos limites da lei, não respondemos por danos de indisponibilidade temporária ou do uso de sites de terceiros.</p>"),
     ("Lei aplicável", "<p>Estes Termos seguem as leis do Brasil. Fica eleito o foro do domicílio do consumidor para resolver eventuais conflitos.</p>")],
    f"Dúvidas sobre estes Termos? Fale com a equipe pelo {wa}.")

with open(os.path.join(HERE, "404.html"), "w", encoding="utf-8") as f:
    f.write(HEAD.format(title="Página não encontrada | Frequência Empresarial", desc="Página não encontrada.", canon='<meta name="robots" content="noindex">').replace('<link rel="stylesheet" href="/legal.css">', '<link rel="stylesheet" href="/legal.css">') + f"""<body class="nf">
  <main class="nf__in">
    <a href="/" aria-label="Frequência Empresarial, início"><img class="nf__logo" src="/assets/logo-creme-480.webp" alt="Frequência Empresarial" width="200" height="66"></a>
    <svg class="nf__sig" viewBox="0 0 400 60" aria-hidden="true"><path d="M0 30 L60 30 L70 12 L80 48 L90 6 L100 54 L110 22 L120 30 L400 30"/></svg>
    <p class="eyebrow">Erro 404</p>
    <h1>Sinal fora de frequência.</h1>
    <p>A página que você procurava não existe ou mudou de lugar. Volte ao início ou fale com a equipe pelo WhatsApp.</p>
    <div class="nf__ctas">
      <a class="b b--lime" href="/">Voltar ao início</a>
      <a class="b b--ghost" href="https://wa.me/{WA}?text=Ol%C3%A1!%20Vim%20pelo%20site%20da%20Frequ%C3%AAncia%20Empresarial%20e%20n%C3%A3o%20encontrei%20a%20p%C3%A1gina%20que%20procurava." target="_blank" rel="noopener">Falar no WhatsApp</a>
    </div>
  </main>
</body>
</html>
""")
print("ok")
