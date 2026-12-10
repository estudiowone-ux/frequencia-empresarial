"""Gera termos.html, privacidade.html e 404.html (mesmo visual da página principal)."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WA = "5511942429283"
UPD = "10 de dezembro de 2026"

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
    "Como a Frequência Empresarial trata dados pessoais na aplicação para o Diagnóstico 360°, na inscrição, no evento e nas mentorias, conforme a LGPD (Lei nº 13.709/2018).",
    "Política de Privacidade",
    "<p>Esta Política explica como a Frequência Empresarial trata os dados pessoais de quem visita o site (o “Site”), aplica para o Diagnóstico 360°, se inscreve na imersão ou contrata uma mentoria, conforme a Lei Geral de Proteção de Dados Pessoais, a LGPD (Lei nº 13.709/2018).</p>\n    <p><strong>Resumo:</strong> o Site não tem banco de dados, não cria conta e não usa cookies próprios nem pixels de anúncio. O formulário de aplicação só monta uma mensagem no seu WhatsApp, e você decide se envia.</p>",
    [("Quem é o controlador", f"<p>A Frequência Empresarial é uma realização de Átila Siqueira e Michael Dias, que decidem sobre o tratamento dos dados (controladores). O canal do encarregado de dados para qualquer assunto de privacidade é o {wa}.</p>"),
     ("Quais dados tratamos", "<ul><li><strong>Navegação:</strong> endereço IP, navegador e páginas acessadas, registrados pela hospedagem e pelos serviços do item 5 para entregar e proteger as páginas.</li><li><strong>Aplicação para o Diagnóstico 360°:</strong> nome, cargo, empresa, site ou Instagram, segmento, tamanho da equipe, faixa de faturamento, principal gargalo e formato de interesse. Esses dados não passam por servidor nosso: o formulário abre o WhatsApp com a mensagem pronta, e só chegam à equipe se você enviar.</li><li><strong>Pré-diagnóstico:</strong> as notas são calculadas só no seu navegador. Elas entram na mensagem da aplicação apenas se você mexeu nelas e enviar.</li><li><strong>Inscrição e pagamento:</strong> nome, CPF ou CNPJ, e-mail, telefone e dados de cobrança, tratados pela plataforma de pagamento indicada no atendimento. Não recebemos número de cartão.</li><li><strong>Evento:</strong> lista de credenciamento, crachá e registros de foto, áudio e vídeo.</li><li><strong>Mentorias:</strong> informações da empresa compartilhadas no diagnóstico, nos exercícios e nas sessões, tratadas como confidenciais.</li></ul>"),
     ("Para que usamos e com qual base legal", "<ul><li>Analisar a aplicação, agendar a conversa e responder mensagens: procedimentos preliminares a contrato, a pedido do titular (art. 7º, V).</li><li>Realizar a inscrição, o evento e as mentorias contratadas: execução de contrato (art. 7º, V).</li><li>Emitir nota fiscal e cumprir obrigações legais e fiscais (art. 7º, II).</li><li>Registrar e divulgar o evento com imagens: autorização prevista nos Termos de Uso, com direito de recusa no credenciamento.</li><li>Avisar sobre próximas edições quem já participou ou aplicou: legítimo interesse (art. 7º, IX), com saída a qualquer momento por um pedido no WhatsApp.</li><li>Manter o Site seguro e funcionando: legítimo interesse (art. 7º, IX).</li></ul><p>Não vendemos, alugamos nem cedemos dados pessoais. Faixa de faturamento e informações da empresa nunca são compartilhadas com outros participantes, palestrantes convidados ou parceiros.</p>"),
     ("Com quem compartilhamos", "<p>Só com quem precisa para entregar o serviço, cada um com política própria:</p><ul><li>WhatsApp (Meta), canal de atendimento.</li><li>Plataforma de pagamento e emissão de nota fiscal indicadas no atendimento.</li><li>Ferramenta de agenda, para a conversa de alinhamento.</li><li>Contabilidade, para obrigações fiscais.</li><li>Local do evento e equipe de credenciamento, apenas nome e documento para a entrada.</li><li>Autoridades, quando houver obrigação legal ou ordem judicial.</li></ul>"),
     ("Serviços de terceiros no Site", "<p>O Site carrega GitHub Pages (hospedagem), Google Fonts (tipografia) e jsDelivr (bibliotecas de animação), que podem receber dados técnicos de navegação. Alguns desses serviços e o WhatsApp guardam dados em servidores fora do Brasil, com as garantias do art. 33 da LGPD.</p>"),
     ("Cookies", "<p>O Site não usa cookies próprios, pixels de anúncio ou ferramentas de análise. Se isso mudar, esta Política será atualizada antes e você poderá recusar os cookies que não forem necessários.</p>"),
     ("Por quanto tempo guardamos", "<ul><li>Aplicações que não viraram contratação: até 12 meses.</li><li>Dados de inscrição, contrato e nota fiscal: 5 anos, pelo prazo legal fiscal.</li><li>Informações de mentoria: durante o contrato e até 12 meses depois, salvo pedido de exclusão antes.</li><li>Fotos e vídeos do evento: enquanto o material estiver em uso de divulgação.</li></ul>"),
     ("Seus direitos", "<p>Pela LGPD (art. 18), você pode pedir a qualquer momento:</p><ul><li>confirmação de que tratamos seus dados e acesso a eles;</li><li>correção de dados incompletos ou desatualizados;</li><li>anonimização, bloqueio ou eliminação de dados desnecessários;</li><li>portabilidade e informação sobre compartilhamentos;</li><li>revogação do consentimento e oposição a tratamentos por legítimo interesse.</li></ul><p>Basta pedir pelo WhatsApp. Respondemos em até 15 dias. Você também pode recorrer à Autoridade Nacional de Proteção de Dados (ANPD).</p>"),
     ("Segurança", "<p>O Site é servido com conexão criptografada (HTTPS) e não guarda dados pessoais em banco de dados próprio. O acesso às conversas e às informações das empresas é restrito à equipe que atende.</p>"),
     ("Menores de idade", "<p>O Site, a imersão e as mentorias são destinados a maiores de 18 anos. Não coletamos de propósito dados de menores.</p>"),
     ("Alterações", "<p>Esta Política pode ser atualizada. A data no topo indica a versão em vigor.</p>")],
    f"Dúvidas sobre privacidade ou pedidos sobre seus dados? Fale com a equipe pelo {wa}.")

doc("termos", "Termos de Uso | Frequência Empresarial",
    "Termos de uso da Frequência Empresarial: aplicação, inscrição na imersão, pagamento, arrependimento, cancelamento, transferência, mentorias, confidencialidade, imagem e propriedade intelectual.",
    "Termos de Uso",
    "<p>Estes Termos valem para o site da Frequência Empresarial (o “Site”), para a aplicação ao Diagnóstico 360°, para a Imersão Frequência e para as mentorias Sintonia Fina e Advisory, realizações de Átila Siqueira e Michael Dias (a “Organização”). Ao usar o Site ou se inscrever, você concorda com eles.</p>",
    [("Os serviços", "<ul><li><strong>Diagnóstico 360°:</strong> aplicação pelo Site e conversa de alinhamento com a equipe ou com os mentores, para entender o momento da empresa e indicar o formato. A conversa não obriga a contratação.</li><li><strong>Imersão Frequência:</strong> evento presencial de um dia, em grupo, com o Método MBI.</li><li><strong>Sintonia Fina e Advisory:</strong> mentorias na empresa e individuais, contratadas por proposta e contrato próprios.</li></ul>"),
     ("Aplicação", "<p>A aplicação não garante vaga. A Organização analisa o perfil para manter o nível da troca na sala e pode recusar uma aplicação que não se encaixe no público do método. As informações enviadas devem ser verdadeiras.</p>"),
     ("Inscrição e pagamento na imersão", "<ul><li>O valor é o publicado no Site na data do atendimento, por pessoa. A inscrição é pessoal.</li><li>A vaga é confirmada com a aprovação do pagamento, feito na plataforma indicada no atendimento. Meios de pagamento e parcelamento são informados antes da compra.</li><li>Data, local e horário são confirmados antes do pagamento. A programação é entregue aos inscritos e pode ter ajustes de ordem e horário no dia.</li><li>Deslocamento, hospedagem e despesas pessoais ficam por conta do participante. O que está incluído no dia (alimentação, materiais) é informado no atendimento.</li></ul>"),
     ("Direito de arrependimento", "<p>Na compra feita fora de estabelecimento comercial, como pelo WhatsApp ou internet, você pode desistir em até 7 dias corridos da confirmação do pagamento, com reembolso integral pelo mesmo meio de pagamento, conforme o art. 49 do Código de Defesa do Consumidor.</p>"),
     ("Cancelamento, transferência e crédito", "<p>Depois do prazo de arrependimento:</p><ul><li><strong>Transferência:</strong> a vaga pode ser passada para outra pessoa, sem custo, com aviso até 48 horas antes do evento.</li><li><strong>Crédito:</strong> o valor pago pode virar crédito para a edição seguinte, com pedido até 15 dias antes do evento.</li><li><strong>Cancelamento com mais de 30 dias de antecedência:</strong> reembolso de 80% do valor pago. Os 20% retidos cobrem custos de reserva de espaço, materiais e taxas.</li><li><strong>Cancelamento com 30 dias ou menos:</strong> não há reembolso, mas a transferência e o crédito continuam valendo nos prazos acima.</li><li><strong>Ausência sem aviso:</strong> não dá direito a reembolso nem a crédito.</li></ul><p>Pedidos são feitos pelo WhatsApp e confirmados por escrito.</p>"),
     ("Cancelamento ou mudança pela Organização", "<p>Se a edição for cancelada ou adiada pela Organização, você escolhe entre o reembolso integral e a vaga na nova data. A Organização pode trocar o local por outro na mesma cidade e ajustar palestrantes convidados, avisando os inscritos. Em caso fortuito ou de força maior (como determinação de autoridade, desastre ou emergência de saúde pública), o evento será remarcado e a vaga mantida, ou o valor devolvido se você não puder comparecer na nova data.</p>"),
     ("Participação no evento", "<ul><li>A entrada é feita no credenciamento, com documento com foto.</li><li>A imersão é destinada a maiores de 18 anos.</li><li>Espera-se conduta respeitosa com participantes, equipe e mentores. A Organização pode retirar do evento quem tiver conduta ofensiva, discriminatória ou que atrapalhe a dinâmica, sem reembolso.</li><li>Não é permitido gravar, transmitir ou fotografar o conteúdo dos slides e das ferramentas para uso comercial ou divulgação sem autorização por escrito.</li></ul>"),
     ("Mentorias", "<p>Sintonia Fina e Advisory seguem a proposta e o contrato assinados, que prevalecem sobre estes Termos. Salvo regra diferente no contrato, sessões podem ser remarcadas com pelo menos 24 horas de aviso; sem esse aviso, a sessão conta como realizada. Os mentores orientam, mas não assumem a gestão nem as decisões da empresa, que continuam sendo do cliente.</p>"),
     ("Confidencialidade", "<p>Números, estratégias e informações da sua empresa compartilhados no diagnóstico, nos exercícios e nas mentorias são tratados como confidenciais pela Organização. Nas atividades em grupo, cada participante decide o que compartilha e se compromete a não divulgar informações de outras empresas que ouvir na sala.</p>"),
     ("Resultados", "<p>A Frequência Empresarial é mentoring com diagnóstico, ferramentas e plano. Números, casos e experiências apresentados refletem trabalhos anteriores. O resultado depende de cada empresa, do mercado e da execução do plano: não há garantia de resultado específico. O conteúdo não substitui orientação contábil, jurídica ou financeira individual.</p>"),
     ("Propriedade intelectual", "<p>Textos, fotos, marcas e logotipos (incluindo Frequência Empresarial, o símbolo FE e o Método MBI, Mentoring Business Intelligence), ferramentas, slides, materiais do evento e o layout do Site são protegidos por lei. O participante recebe licença de uso pessoal e interno na própria empresa. É proibido copiar, revender, ministrar ou adaptar esse material para terceiros sem autorização por escrito.</p>"),
     ("Uso de imagem", "<p>O evento é fotografado e filmado. Ao participar, você autoriza, de forma gratuita, o uso da sua imagem e voz captadas no evento para registro e divulgação da Frequência Empresarial, em qualquer meio e sem prazo. Quem não quiser aparecer deve avisar no credenciamento e recebe identificação para não ser destacado nos registros. Depoimentos com nome e empresa só são publicados com autorização específica.</p>"),
     ("Site, aplicação e pré-diagnóstico", "<p>O pré-diagnóstico é uma autoavaliação indicativa calculada no seu navegador. A aplicação monta uma mensagem no WhatsApp que só é enviada se você confirmar (veja a Política de Privacidade). Ao usar o Site, você concorda em não prejudicar o seu funcionamento nem extrair conteúdo de forma automatizada para fins comerciais.</p>"),
     ("Responsabilidade", "<p>Trabalhamos para manter o Site no ar e as informações corretas, mas ele pode ter instabilidades ou imprecisões pontuais. Nos limites da lei, a Organização não responde por indisponibilidade temporária, por sites de terceiros nem por objetos pessoais deixados no local do evento.</p>"),
     ("Lei aplicável", "<p>Estes Termos seguem as leis do Brasil, incluindo o Código de Defesa do Consumidor. Fica eleito o foro do domicílio do consumidor para resolver eventuais conflitos.</p>")],
    f"Dúvidas sobre estes Termos, cancelamento ou transferência? Fale com a equipe pelo {wa}.")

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
