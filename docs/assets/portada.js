// Portada scrollytelling con GSAP ScrollTrigger.
(function () {
  // Fallback si GSAP (CDN) no cargó: mostrar los capítulos apilados y usables.
  if (!window.gsap || !window.ScrollTrigger) {
    document.querySelectorAll('.chapter').forEach(function (c) { c.style.opacity = 1; c.style.position = 'relative'; });
    var st = document.querySelector('.stage'); if (st) st.style.position = 'static';
    var sc = document.querySelector('.scroller'); if (sc) sc.style.display = 'none';
    return;
  }
  gsap.registerPlugin(ScrollTrigger);
  var labels = [document.querySelector('.l0'), document.querySelector('.l1'), document.querySelector('.l2')];
  var fill = document.querySelector('.fill');

  var tl = gsap.timeline({
    scrollTrigger: {
      trigger: '.scroller', start: 'top top', end: 'bottom bottom', scrub: 1,
      onUpdate: function (self) {
        var p = self.progress;
        if (fill) fill.style.transform = 'scaleX(' + p + ')';
        var idx = p < 0.34 ? 0 : (p < 0.72 ? 1 : 2);
        labels.forEach(function (l, i) { if (l) l.classList.toggle('on', i === idx); });
      }
    }
  });

  tl.to('.c1', { opacity: 0, duration: 1 }, 0.9)
    .fromTo('.c2', { opacity: 0 }, { opacity: 1, duration: 1 }, 0.9)
    .fromTo('.teaser', { scale: 0.8, filter: 'brightness(.45)' }, { scale: 1, filter: 'brightness(1)', duration: 2.2 }, 1.0)
    .to('.teaser .veil', { opacity: 0, duration: 1.4 }, 1.2)
    .fromTo('.c2 .cap', { y: 34, opacity: 0, filter: 'blur(8px)' }, { y: 0, opacity: 1, filter: 'blur(0px)', duration: 1 }, 1.9)
    .to('.c2', { opacity: 0, duration: 1 }, 3.4)
    .to('.snow', { opacity: 0.12, duration: 1 }, 3.4)
    .fromTo('.c3', { opacity: 0 }, { opacity: 1, duration: 1 }, 3.4)
    .fromTo('.c3 h2,.c3 .k', { y: 26, opacity: 0 }, { y: 0, opacity: 1, duration: 0.8, stagger: 0.1 }, 3.9)
    .fromTo('.c3 .tile', { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.8, stagger: 0.08 }, 4.1)
    .fromTo('.c3 .foot', { opacity: 0 }, { opacity: 1, duration: 0.6 }, 4.6);
})();
