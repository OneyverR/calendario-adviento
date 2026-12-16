// Subpágina de cada caja: reveal del video, "video si existe" y reveals de texto.
(function () {
  // 1) Entrada cinematográfica
  requestAnimationFrame(function () {
    requestAnimationFrame(function () { document.body.classList.add('ready'); });
  });

  // 2) Mostrar el reproductor solo si existe docs/videos/cajaN.mp4
  var stage = document.querySelector('.stagevid[data-video]');
  if (stage) {
    var src = stage.getAttribute('data-video');
    var probe = document.createElement('video');
    probe.preload = 'metadata'; probe.muted = true;
    probe.addEventListener('loadeddata', function () {
      var v = document.createElement('video');
      v.controls = true; v.setAttribute('playsinline', ''); v.preload = 'metadata';
      var poster = stage.getAttribute('data-poster'); if (poster) v.poster = poster;
      v.src = src;
      var img = stage.querySelector('.poster'); if (img) img.remove();
      var soon = stage.querySelector('.soon'); if (soon) soon.remove();
      stage.insertBefore(v, stage.firstChild);
    });
    probe.src = src;
  }

  // 3) Parallax sutil del video (mouse + giro del teléfono)
  var tx = 0, ty = 0, cx = 0, cy = 0, running = false;
  function loop() {
    cx += (tx - cx) * 0.08; cy += (ty - cy) * 0.08;
    if (stage) stage.style.transform = 'translate(' + (cx * 10) + 'px,' + (cy * 10) + 'px)';
    requestAnimationFrame(loop);
  }
  if (stage && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
    setTimeout(function () { if (!running) { running = true; loop(); } }, 1400);
    addEventListener('mousemove', function (e) { tx = (e.clientX / innerWidth - .5) * 2; ty = (e.clientY / innerHeight - .5) * 2; });
    addEventListener('deviceorientation', function (e) { if (e.gamma == null) return; tx = Math.max(-1, Math.min(1, e.gamma / 30)); ty = Math.max(-1, Math.min(1, (e.beta - 45) / 30)); });
  }

  // 4) Reveal del mensaje al hacer scroll
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { threshold: 0.2 });
  document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
})();
