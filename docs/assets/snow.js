// Nevada sutil y ligera. Respeta "prefers-reduced-motion".
(function () {
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var cv = document.querySelector('.snow');
  if (!cv) return;
  var ctx = cv.getContext('2d');
  var flakes = [];
  function size() {
    cv.width = window.innerWidth;
    cv.height = window.innerHeight;
    var n = Math.min(70, Math.round(cv.width / 14));
    flakes = [];
    for (var i = 0; i < n; i++) {
      flakes.push({
        x: Math.random() * cv.width,
        y: Math.random() * cv.height,
        r: Math.random() * 1.8 + 0.6,
        s: Math.random() * 0.5 + 0.2,
        d: Math.random() * Math.PI * 2
      });
    }
  }
  function draw() {
    ctx.clearRect(0, 0, cv.width, cv.height);
    ctx.fillStyle = 'rgba(228,204,134,0.75)';
    for (var i = 0; i < flakes.length; i++) {
      var f = flakes[i];
      ctx.globalAlpha = 0.35 + Math.sin(f.d) * 0.25;
      ctx.beginPath();
      ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
      ctx.fill();
      f.y += f.s;
      f.x += Math.sin(f.d) * 0.3;
      f.d += 0.01;
      if (f.y > cv.height + 5) { f.y = -5; f.x = Math.random() * cv.width; }
    }
    ctx.globalAlpha = 1;
    requestAnimationFrame(draw);
  }
  size();
  window.addEventListener('resize', size);
  draw();
})();
