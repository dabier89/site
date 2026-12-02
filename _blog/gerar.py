"""Gera as páginas do blog do site (versão de produção).
Uso (na raiz do repositório):  python3 _blog/gerar.py
Lê os artigos de _blog/posts.py e atualiza: blog/<slug>.html, blog.html,
os 3 cards do blog na página inicial (index.html) e o sitemap.xml.
A pasta _blog não é publicada pelo GitHub Pages (pastas com _ são ignoradas)."""
import re,os,json,sys,html as H,datetime
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(RAIZ,'_blog')); from posts import POSTS
os.chdir(RAIZ)
SITE='https://www.drdanielcaraca.com.br'
MES=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']
def dt(s): y,m,d=s.split('-'); return f'{int(d)} de {MES[int(m)-1]} de {y}'
base=open('faq.html',encoding='utf8').read()
top=base[base.index('<body>')+7:base.index('<main>')]
top=top.replace(' aria-current="page"','').replace('<a href="blog.html">Blog</a>','<a href="blog.html" aria-current="page">Blog</a>')
bottom=base[base.index('</main>')+7:]
def head(title,desc,url,tipo='article',extra=''):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="stylesheet" href="assets/estilo.css">
<script src="assets/analytics.js" defer></script>
{extra}</head>
<body>
'''
def up(s): return re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|\.\./|data:)([^"]+)"',r'\1="../\2"',s)
def words(b): return len(re.sub('<[^>]+>',' ',b).split())
def mins(p): return max(1,round(words(p['body'])/200))
bysl={p['slug']:p for p in POSTS}
AUTHOR='''<div class="author-box"><img src="assets/img/retrato-do-dr-daniel-bier-caraca-em-tern.webp" alt="Dr. Daniel Bier Caraça" width="96" height="120"><div><span class="eyebrow">Sobre o autor</span><strong>Dr. Daniel Bier Caraça</strong><p>Ginecologista e obstetra formado pela FMUSP, com residência no Hospital das Clínicas da FMUSP. Atua com foco em endometriose e cirurgia minimamente invasiva no Hospital Israelita Albert Einstein.</p><small>CRM-SP 124.916 · Ginecologia e Obstetrícia RQE 83280 · Endoscopia Ginecológica RQE 832801</small><a class="more-link" href="o-medico.html">Conheça o médico →</a></div></div>'''
def card(p):
    return f'''<article class="post-card"><span class="post-cat">{p['cat']}</span><h3><a href="blog/{p['slug']}.html">{p['title']}</a></h3><p>{p['desc']}</p><div class="post-meta">{dt(p['date'])} · {mins(p)} min de leitura</div><a class="more-link" href="blog/{p['slug']}.html" aria-label="Ler: {H.escape(p['title'])}">Ler artigo →</a></article>'''
os.makedirs('blog',exist_ok=True)
for p in POSTS:
    ld={"@context":"https://schema.org","@type":"MedicalWebPage","headline":p['title'],"description":p['desc'],"datePublished":p['date'],"inLanguage":"pt-BR",
        "author":{"@type":"Physician","@id":SITE+"/#medico","name":"Dr. Daniel Bier Caraça","identifier":"CRM-SP 124916","url":SITE+"/o-medico.html"},"reviewedBy":{"@id":SITE+"/#medico"}}
    body=f'''<article class="post">
<div class="post-top"><div class="breadcrumbs"><a href="index.html">Início</a> &nbsp;/&nbsp; <a href="blog.html">Blog</a></div><span class="post-cat">{p['cat']}</span><h1>{p['title']}</h1><div class="post-byline">Por <a href="o-medico.html">Dr. Daniel Bier Caraça</a> · CRM-SP 124.916 &nbsp;|&nbsp; {dt(p['date'])} · {mins(p)} min de leitura</div></div>
<div class="post-body">{p['body']}
<p class="post-disclaimer">Este conteúdo tem caráter informativo e não substitui a consulta médica. Cada caso deve ser avaliado individualmente.</p>
<section class="post-refs"><h2>Referências</h2><ol>{''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{n} ↗</a></li>' for n,u in p['refs'])}</ol></section>
{AUTHOR}
</div></article>
<section class="post-related"><h2>Leia também</h2><div class="post-grid">{''.join(card(bysl[s]) for s in p['related'] if s in bysl)}</div></section>
<div class="page-end"><div><h2>Ficou com alguma dúvida?</h2><p>Agende uma consulta presencial ou on-line para avaliar o seu caso.</p></div><a class="button" href="index.html#contato">Agendar consulta</a></div>'''
    url=f'{SITE}/blog/{p["slug"]}.html'
    page=head(p['title']+' | Dr. Daniel Bier Caraça',p['desc'],'@@URL@@',extra='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n')+top+'<main>\n'+body+'\n</main>'+bottom
    page=up(page).replace('../@@URL@@',url).replace('@@URL@@',url)
    open(f'blog/{p["slug"]}.html','w',encoding='utf8').write(page)
ordered=sorted(POSTS,key=lambda p:p['date'],reverse=True)
lst=f'''<div class="page-top blog-top"><div class="breadcrumbs"><a href="index.html">Início</a> &nbsp;/&nbsp; Blog</div><span class="eyebrow">Blog</span><h1>Informação de qualidade<br>sobre a saúde da mulher.</h1><p>Artigos escritos e revisados pelo Dr. Daniel Bier Caraça sobre endometriose, cirurgia minimamente invasiva, ginecologia e obstetrícia.</p></div>
<section class="section blog-list"><div class="post-grid">{''.join(card(p) for p in ordered)}</div></section>
<div class="page-end"><div><h2>O próximo passo começa com uma conversa.</h2><p>Agende sua consulta presencial ou on-line.</p></div><a class="button" href="index.html#contato">Agendar consulta</a></div>'''
# preserva a ilustração do topo do blog, se existir na versão atual
old=open('blog.html',encoding='utf8').read() if os.path.exists('blog.html') else ''
if '<section class="section blog-list">' in old:
    a=old.index('<main>\n')+7; b=old.index('<section class="section blog-list">')
    lst=old[a:b]+lst[lst.index('<section class="section blog-list">'):]
open('blog.html','w',encoding='utf8').write(head('Blog | Dr. Daniel Bier Caraça','Artigos sobre endometriose, cirurgia minimamente invasiva, ginecologia e obstetrícia, escritos pelo Dr. Daniel Bier Caraça.',f'{SITE}/blog.html','website')+top+'<main>\n'+lst+'\n</main>'+bottom)
# página inicial: 3 artigos mais recentes
ix=open('index.html',encoding='utf8').read()
ix=re.sub(r'(<section class="section blog-home" id="blog-destaque">.*?<div class="post-grid">).*?(</div></section>)',lambda m:m.group(1)+''.join(card(p) for p in ordered[:3])+m.group(2),ix,count=1,flags=re.S)
open('index.html','w',encoding='utf8').write(ix)
# sitemap
hoje=datetime.date.today().isoformat()
sm=open('sitemap.xml',encoding='utf8').read()
for p in POSTS:
    loc=f'{SITE}/blog/{p["slug"]}.html'
    if loc not in sm: sm=sm.replace('</urlset>',f'  <url><loc>{loc}</loc><lastmod>{p["date"]}</lastmod></url>\n</urlset>')
sm=re.sub(r'(<loc>'+re.escape(SITE)+r'/(?:blog\.html)?</loc><lastmod>)[^<]+',lambda m:m.group(1)+hoje,sm)
open('sitemap.xml','w',encoding='utf8').write(sm)
print('ok:',', '.join(p['slug'] for p in ordered))
