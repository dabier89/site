# Guia do blog — Dr. Daniel Bier Caraça

Este guia é lido toda terça-feira pela rotina que prepara o artigo da semana.
A pasta `_blog/` não é publicada no site (o GitHub Pages ignora pastas iniciadas por `_`).

## Fluxo semanal
1. Escolher o tema: o primeiro item **pendente** do banco de temas abaixo, salvo se houver
   motivo melhor (data comemorativa, campanha de saúde, novidade relevante). Nunca repetir um tema publicado.
2. Pesquisar em fontes primárias e atuais: diretrizes (ESHRE, FEBRASGO, ACOG, RCOG, NICE, Ministério da Saúde/SUS,
   OMS, CFM) e artigos indexados no PubMed. Conferir cada link de referência antes de usá-lo.
3. Escrever o artigo e acrescentá-lo **no topo** da lista `POSTS` em `_blog/posts.py`
   (mesmo formato dos existentes: slug, title, cat, date, desc, body, refs, related).
4. Rodar `python3 _blog/gerar.py` na raiz do repositório. Ele atualiza o artigo, a página do blog,
   os 3 cards da página inicial e o sitemap.
5. Enviar a prévia ao Dr. Daniel e **esperar a aprovação dele**. Nada vai ao ar sem um "aprovado" explícito.
6. Após a aprovação: marcar o tema como publicado neste guia, fazer commit e push na branch `main`,
   e conferir em https://www.drdanielcaraca.com.br/blog.html que o artigo entrou no ar.

## Padrão do artigo
- **Público:** pacientes leigas. Linguagem clara, acolhedora e precisa, em português do Brasil.
  Termos técnicos sempre explicados na primeira vez em que aparecem.
- **Tamanho (definido com o Dr. Daniel em 01/12/2026):** varia conforme o tema, com texto enxuto, sem repetições.
  - Perguntas pontuais (ex.: "dor na relação é normal?"): 600 a 800 palavras (3 a 4 minutos de leitura).
  - Temas amplos: até cerca de 1.000 palavras (5 minutos).
  - Se o tema pedir mais do que isso, dividir em dois artigos em vez de alongar.
- **Estrutura do `body` (HTML):** um parágrafo de abertura `<p class="lead">`, 3 a 6 seções `<h2>` (3 a 4 nos artigos curtos),
  listas `<ul>` quando ajudarem e um bloco final
  `<div class="callout"><strong>…</strong><p>…</p></div>`, com sinais de alerta ou quando procurar atendimento.
  Não incluir o aviso de "caráter informativo", as referências nem o quadro do autor: o gerador acrescenta esses itens.
- **Campo `desc`:** resumo de 140 a 160 caracteres, usado no Google e nos cards.
- **Campo `cat`:** uma destas categorias: Endometriose, Cirurgia, Ginecologia, Obstetrícia, Exames.
- **Campo `slug`:** em minúsculas, sem acentos, palavras separadas por hífen, com a palavra-chave principal.
- **Campo `title`:** formulado como a paciente pesquisaria no Google. Perguntas funcionam bem.
- **Campo `refs`:** 3 a 5 referências reais, como tuplas `('Autor et al. Título. Revista. Ano', 'URL')`.
  Preferir DOI ou PubMed e diretrizes oficiais.
- **Campo `related`:** 2 slugs de artigos já publicados com tema próximo.
- **Campo `date`:** a data da terça-feira da publicação (AAAA-MM-DD).

## Regras do CFM (Resolução CFM nº 2.336/2023) e de precisão clínica
- Não prometer resultados nem garantir cura. Não usar termos como "o melhor", "único", "100%" ou "sem riscos".
- Não usar o título "especialista em endometriose". As especialidades registradas são
  Ginecologia e Obstetrícia (RQE 83280) e Endoscopia Ginecológica (RQE 832801).
- Não fazer autopromoção sensacionalista nem comparação com outros médicos.
  Não citar preços, convênios específicos ou casos de pacientes identificáveis.
- Toda afirmação clínica precisa ter base em diretriz ou evidência. Indicar quando o tema é
  controverso ou quando as evidências são limitadas.
- Usar a nomenclatura atual: SOMP (síndrome ovariana metabólica poliendócrina), e não SOP.
  Na primeira menção, explicar que é o novo nome da antiga SOP.
- Sempre reforçar que a avaliação é individual e não substitui a consulta.

## Banco de temas
Legenda: [ ] pendente · [x] publicado (com data)

- [x] Cólica menstrual forte é normal? (2026-11-25)
- [x] Endometriose profunda: o que é e como é feito o diagnóstico (2026-11-25)
- [x] Ultrassom com preparo intestinal (2026-11-25)
- [x] Endometriose e fertilidade: é possível engravidar? (2026-12-01)
- [x] Adenomiose: o que é, sintomas e tratamento (2026-12-08)
- [x] Tratamento clínico da endometriose: opções hormonais (2026-12-15)
- [ ] Endometriose: quando a cirurgia é indicada (combinado com o Dr. Daniel para a terça seguinte ao tratamento clínico; citar e linkar o artigo de tratamento clínico; usar Zakhari A et al. Hum Reprod Update 2021, doi 10.1093/humupd/dmaa033, sobre tratamento hormonal após a cirurgia)
- [ ] Cirurgia robótica em ginecologia: quando faz sentido
- [ ] Miomas uterinos: quando tratar e quais são as opções
- [ ] Histeroscopia: como é o exame e quando é usada para cirurgia
- [ ] SOMP (antiga SOP): o que muda com o novo nome
- [ ] Dor na relação sexual (dispareunia): causas e quando investigar
- [ ] Endometriose intestinal: sintomas e tratamento
- [ ] Endometrioma (cisto de endometriose no ovário): operar ou acompanhar?
- [ ] Recuperação após laparoscopia: o que esperar nas primeiras semanas
- [ ] Vacinas na gestação: o que é recomendado (incluindo a vacina contra o VSR, a Abrysvo)
- [ ] Pré-natal: exames de cada trimestre
- [ ] Endometriose na adolescência: sinais de alerta
- [ ] Sangramento uterino anormal: quando se preocupar
- [ ] Pólipo endometrial: diagnóstico e tratamento
- [ ] HPV e exame preventivo: o que mudou no rastreamento
- [ ] Menopausa: sintomas e terapia hormonal
- [ ] Como se preparar para a primeira consulta de endometriose
- [ ] Teleconsulta em ginecologia: o que pode e o que não pode ser feito a distância
