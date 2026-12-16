// Cortina de transición cohesiva entre páginas.
//  - Al cargar cualquier página: la cortina se "abre" revelando el contenido.
//  - Al pulsar un enlace interno: la cortina se "cierra" y luego navega.
//  - Flujo del QR: la portada recibe ?c=N, muestra la intro un instante y
//    avanza sola a cajaN.html (primero la parte principal, luego la caja).
(function () {
  var html = document.documentElement;
  if (html.className.indexOf('js') === -1) return;      // sin JS: sin cortina
  var curtain = document.querySelector('.curtain');
  if (!curtain) return;

  var params = new URLSearchParams(location.search);
  var isPortada = document.body.classList.contains('portada');
  var c = isPortada ? params.get('c') : null;
  var cajaNum = /^[1-6]$/.test(c || '') ? c : null;

  // Si venimos del QR a la portada: bloquear scroll hasta avanzar.
  if (cajaNum) { html.style.overflow = 'hidden'; document.body.style.overflow = 'hidden'; }

  function open() {   // abrir la cortina (revelar)
    // setTimeout (no rAF): se dispara aunque la pestaña esté en segundo plano,
    // así la cortina nunca se queda cerrada.
    setTimeout(function () {
      curtain.classList.add('lift');
      setTimeout(function () { curtain.classList.add('done'); }, 950);
    }, 60);
  }

  var navigating = false;
  function close(href) {   // cerrar la cortina y navegar
    if (navigating) return;
    navigating = true;
    curtain.classList.remove('done', 'lift');
    void curtain.offsetWidth;            // reinicia la transición
    curtain.classList.add('cover');
    setTimeout(function () { location.href = href; }, 820);
  }

  open();

  // Auto-avance del QR: portada -> caja
  if (cajaNum) {
    setTimeout(function () { close('caja' + cajaNum + '.html'); }, 2200);
  }

  // Interceptar enlaces internos para transicionar con la cortina
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a') : null;
    if (!a) return;
    var href = a.getAttribute('href');
    if (!href) return;
    if (a.target === '_blank' || href.charAt(0) === '#' ||
        /^(https?:|mailto:|tel:)/i.test(href)) return;   // externos/anclas: normal
    e.preventDefault();
    close(href);
  }, true);

  // Si la página se restaura desde el back/forward cache, dejarla destapada.
  window.addEventListener('pageshow', function (e) {
    if (e.persisted) { navigating = false; curtain.classList.add('lift', 'done'); curtain.classList.remove('cover'); }
  });
})();
