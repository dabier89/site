# Manual do site — www.drdanielcaraca.com.br

Este é o documento de referência para continuar o trabalho no site em qualquer conversa nova.
A pasta `_docs/` não é publicada: o GitHub Pages ignora pastas que começam com `_`.
Atualizado em 27/11/2026.

## Visão geral
- **Médico:** Dr. Daniel Bier Caraça.
  - Ginecologia e Obstetrícia, CRM-SP 124916, RQE 83280.
  - Endoscopia Ginecológica, RQE 832801.
  - Graduação e residência na FMUSP.
- **Atendimento:** Hospital Israelita Albert Einstein, unidades Morumbi e Parque da Cidade.
  E, a partir de fevereiro de 2027, no Einstein Pinheiros (Rua João Moura, 740, esquina com a Rua Teodoro Sampaio, CEP 05412-001, tel. (11) 2151-8709).
  Agenda de Pinheiros aberta desde 10/12/2026: faixa "Novo local" no topo da página inicial e card em "Locais de atendimento".
  Depois que os atendimentos começarem, trocar o selo do card para "Atendimento atual" e retirar a faixa do topo.
- **Foco:** endometriose, incluindo a profunda, e cirurgia minimamente invasiva (laparoscopia, robótica e histeroscopia).
  Atende também ginecologia geral, obstetrícia e telemedicina.
- **Tecnologia:** site estático em HTML e CSS, todo o estilo em `assets/estilo.css`, imagens em webp.
  Não há framework nem etapa de build, exceto no blog (ver abaixo).

## Hospedagem e domínios
- **Repositório:** github.com/dabier89/site, branch `main`, pasta raiz.
  O GitHub Pages publica automaticamente a cada push, em 1 a 2 minutos.
- **Arquivo `CNAME`:** contém `www.drdanielcaraca.com.br`. Não apagar.
- **HTTPS:** ativo, com "Enforce HTTPS" ligado desde 27/11/2026.
- **DNS no Registro.br** (domínio drdanielcaraca.com.br):
  - 4 registros A: 185.199.108.153, 185.199.109.153, 185.199.110.153 e 185.199.111.153.
  - CNAME `www` → dabier89.github.io.
  - TXT `google-site-verification=…`: verifica o Search Console. Não remover.
  - TXT `v=spf1 -all`.
- **Domínio antigo drdanielbiercaraca.com** (Squarespace Domains, vence em 25/08/2027):
  - Redireciona de forma permanente (301) para https://www.drdanielcaraca.com.br, tanto a raiz quanto o www, sem encaminhar caminhos.
  - Mantém os registros MX do Google Workspace intactos.
  - O antigo Google Sites ficou desvinculado.
- **Google Search Console:** propriedade de domínio verificada na conta dabier89@gmail.com, com sitemap enviado.
- **Google Perfil da Empresa:** descrição, WhatsApp e 7 serviços atualizados em 11/2026.

## Contatos usados no site
- **WhatsApp do consultório:** (11) 94541-0251, link `https://wa.me/5511945410251`.
  É o número certo para pacientes.
  - O (11) 2151-1681 é da unidade do Einstein e **não** é o WhatsApp do consultório.
- **Telefones:** (11) 2151-9293 (Morumbi) e (11) 2151-8709.
- **Perfis profissionais (desde 08/12/2026):** botões na página "O médico", seção "Formação e atuação", e no `sameAs` do JSON-LD de todas as páginas.
  - Lattes: http://lattes.cnpq.br/9633449435630348
  - LinkedIn: https://www.linkedin.com/in/drdanielcaraca/
  - ORCID: https://orcid.org/0000-0002-2288-8202
- **Instagram:** @dr.danielcaraca.
  - Usa os links nativos da bio: Site, Agendar Consulta (WhatsApp), Blog, Endometriose e Telemedicina.
  - O Linktree foi abandonado.

## Páginas
- `index.html`: início. Tem o botão flutuante de WhatsApp, 3 cards do blog (gerados automaticamente) e a seção "Conheça o Dr. Daniel".
- `endometriose.html`
- `cirurgia-minimamente-invasiva.html`: inclui o tópico de histeroscopia, com foto.
- `ginecologia.html`: usa SOMP (síndrome ovariana metabólica poliendócrina), o novo nome da SOP.
- `obstetricia.html`: vacinas, incluindo a Abrysvo (VSR), aplicada no SUS a partir de 28 semanas, em dose única.
- `o-medico.html`
- `telemedicina.html`
- `faq.html`
- `blog.html`
- `blog/*.html`
- `404.html`: usa caminhos absolutos.
- `sitemap.xml` e `robots.txt`
- **Não há formulário de contato:** todo o contato é feito por WhatsApp e telefone.

## Blog
- **Arquivos:** os artigos ficam em `_blog/posts.py`.
  - O gerador é `python3 _blog/gerar.py`, rodado na raiz.
  - Ele atualiza os artigos, o `blog.html`, os cards da página inicial e o sitemap.
- **Regras:** padrão editorial, regras do CFM e banco de temas estão em `_blog/GUIA.md`.
- **Automação semanal:** a tarefa agendada "Blog semanal — Dr. Daniel Caraça" roda toda terça às 6h43 (horário de São Paulo).
  - Ela escreve o artigo e mostra a prévia.
  - **Só publica após um "aprovado" explícito do Dr. Daniel.**
- **Frequência:** semanal nos 3 primeiros meses (até fim de fevereiro de 2027). Depois, avaliar se passa a quinzenal.

## Decisões de design (respeitar)
- **Cores:** azul-petróleo `#23475a`, marrom `#a27748` e fundo creme.
  - Títulos em Georgia.
  - Logo "Dr. Daniel Caraça – ginecologia e obstetrícia".
- **Fotos:** sempre com cantos arredondados.
- **Fotos escolhidas pelo Dr. Daniel:**
  - Retrato de terno ao lado de "Nossos pilares".
  - Foto do Centro de Excelência na página de Cirurgia. Não usar foto de cirurgia aberta.
  - Foto do parto na Obstetrícia.
  - Foto no consultório na Ginecologia, com o anel removido digitalmente.
  - Foto de carimbo e caneta na Telemedicina.
- **Botão "Agendar consulta" no cabeçalho:** fundo azul-petróleo; marrom ao passar o mouse.
- **Rodapé:** fundo fixo, no estilo de "cards flutuando".
  - Logo-símbolo discreto ao fundo e padrão de linhas.
  - Logos do CFM e do Cremesp.
- **No celular:** o link "Conheça o médico →" fica numa linha própria, abaixo do botão.

## Regras de conteúdo (CFM e precisão)
- Seguir a Resolução CFM nº 2.336/2023 sobre publicidade médica.
  - Sem promessas de resultado.
  - Sem o título "especialista em endometriose".
  - Sem sensacionalismo.
  - Sem preços.
  - Sem casos identificáveis.
- **Linguagem:** clinicamente precisa, baseada em evidência e acessível a leigas.

## Como fazer alterações
1. Editar os arquivos no repositório.
2. Conferir no celular (402 px) e no desktop. Há uma prévia privada em artifact ("Site Dr. Daniel Caraça — prévia"), que é opcional.
3. Fazer commit e push na `main`.
4. Conferir o site no ar.

**Assinatura dos commits:** user.name "Daniel Caraça", e-mail dabier89@users.noreply.github.com.

## Pendências e ideias
- Página ou aba "Vídeos", quando o Dr. Daniel gravar conteúdos. Hoje ele só tem Instagram.
- Fev/2027: retirar a faixa "Novo local" e trocar o selo do card de Pinheiros para "Atendimento atual".
- Foto do parto em resolução maior, se houver.
- Ferramenta de estatísticas de acesso, para medir a origem das visitas. O Instagram já marca os links com `utm_source=ig`.
- Fotos novas no Google Perfil da Empresa: o próprio Dr. Daniel vai subir.
- Gestão do Instagram: tratar numa conversa à parte.

## Medição de visitas (Google Analytics 4)
- Conta "Dr. Daniel Bier Caraça" na conta Google dabier89@gmail.com, propriedade drdanielcaraca.com.br, ID de medição `G-KHECW3CH9K` (criado em 01/12/2026).
- Código em `assets/analytics.js`, incluído no `<head>` de todas as páginas e no modelo do blog (`_blog/gerar.py`).
- LGPD: o Analytics só carrega depois que a visitante clica em "Aceitar" no aviso de cookies. A escolha fica salva no navegador.
- Eventos de contato: `contato_whatsapp` (links wa.me) e `contato_telefone` (links tel:). Marcados como eventos principais no GA4 em 04/12/2026.
- Ao criar páginas novas, incluir `<script src="assets/analytics.js" defer></script>` logo após o link do `estilo.css`.
