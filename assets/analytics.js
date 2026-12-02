/* Medição de visitas (Google Analytics 4) com consentimento — LGPD.
   O Analytics só é carregado depois que a visitante clica em "Aceitar".
   A escolha fica salva no navegador; "Recusar" não carrega nada.
   Eventos: contato_whatsapp (links wa.me) e contato_telefone (links tel:). */
(function () {
  var GA_ID = 'G-KHECW3CH9K';
  var KEY = 'consentimento-medicao';

  function lerEscolha() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }
  function salvarEscolha(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
  }

  function carregarGA() {
    if (window.__gaCarregado) return;
    window.__gaCarregado = true;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag('js', new Date());
    gtag('config', GA_ID, { anonymize_ip: true });
  }

  // Conta cliques em WhatsApp e telefone (só se a medição foi aceita)
  document.addEventListener('click', function (ev) {
    if (!window.__gaCarregado || !window.gtag) return;
    var a = ev.target.closest ? ev.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var nome = null;
    if (/wa\.me|api\.whatsapp\.com/.test(href)) nome = 'contato_whatsapp';
    else if (/^tel:/i.test(href)) nome = 'contato_telefone';
    if (nome) {
      gtag('event', nome, {
        link_url: href,
        pagina: location.pathname,
        transport_type: 'beacon'
      });
    }
  }, true);

  function mostrarAviso() {
    var box = document.createElement('div');
    box.className = 'aviso-cookies';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-live', 'polite');
    box.setAttribute('aria-label', 'Aviso sobre cookies');
    box.innerHTML =
      '<p>Usamos cookies de medição (Google Analytics) apenas para entender, de forma agregada, ' +
      'como o site é visitado. Nenhuma informação de saúde é coletada.</p>' +
      '<div class="aviso-cookies-botoes">' +
      '<button type="button" class="aviso-recusar">Recusar</button>' +
      '<button type="button" class="aviso-aceitar">Aceitar</button>' +
      '</div>';
    var css = document.createElement('style');
    css.textContent =
      '.aviso-cookies{position:fixed;left:16px;bottom:16px;z-index:9999;max-width:420px;' +
      'background:#fff;color:#23475a;border:1px solid #e3ddd3;border-radius:14px;' +
      'box-shadow:0 8px 28px rgba(0,0,0,.14);padding:16px 18px;font-size:14px;line-height:1.45}' +
      '.aviso-cookies p{margin:0 0 12px}' +
      '.aviso-cookies-botoes{display:flex;gap:10px;justify-content:flex-end}' +
      '.aviso-cookies button{font:inherit;cursor:pointer;border-radius:999px;padding:8px 18px;' +
      'border:1px solid #23475a}' +
      '.aviso-recusar{background:transparent;color:#23475a}' +
      '.aviso-aceitar{background:#23475a;color:#fff}' +
      '.aviso-aceitar:hover{background:#a27748;border-color:#a27748}' +
      '@media (max-width:520px){.aviso-cookies{left:10px;right:10px;bottom:84px;max-width:none}}';
    document.head.appendChild(css);
    document.body.appendChild(box);
    box.querySelector('.aviso-aceitar').addEventListener('click', function () {
      salvarEscolha('aceito'); box.remove(); carregarGA();
    });
    box.querySelector('.aviso-recusar').addEventListener('click', function () {
      salvarEscolha('recusado'); box.remove();
    });
  }

  function iniciar() {
    var escolha = lerEscolha();
    if (escolha === 'aceito') carregarGA();
    else if (escolha !== 'recusado') mostrarAviso();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();
