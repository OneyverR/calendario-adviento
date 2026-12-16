// Muestra el reproductor solo si el video de la caja existe.
// Mientras no exista docs/videos/cajaN.mp4, se mantiene el póster (placeholder).
document.querySelectorAll('.stage[data-video]').forEach(function (stage) {
  var src = stage.getAttribute('data-video');
  var poster = stage.getAttribute('data-poster');
  var probe = document.createElement('video');
  probe.preload = 'metadata';
  probe.muted = true;
  probe.addEventListener('loadeddata', function () {
    var v = document.createElement('video');
    v.controls = true;
    v.setAttribute('playsinline', '');
    v.preload = 'metadata';
    if (poster) v.poster = poster;
    v.src = src;
    var img = stage.querySelector('.poster');
    if (img) img.remove();
    var soon = stage.querySelector('.soon');
    if (soon) soon.remove();
    stage.appendChild(v);
  });
  // Si el archivo no existe (error), no se hace nada: queda el póster.
  probe.src = src;
});
