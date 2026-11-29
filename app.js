(() => {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!window.gsap || !window.ScrollTrigger || reduced) return;

  gsap.registerPlugin(ScrollTrigger);

  const intro = gsap.timeline({ defaults: { ease: 'power3.out' } });
  intro.from('.site-header', { y: -22, autoAlpha: 0, duration: 0.65 })
    .from('.hero-kicker', { y: 18, autoAlpha: 0, duration: 0.55 }, '-=0.2')
    .from('.hero-overline', { y: 20, autoAlpha: 0, duration: 0.5 }, '-=0.35')
    .from('.hero h1 .line > span', { yPercent: 110, duration: 1.05, stagger: 0.12 }, '-=0.3')
    .from('.hero-lead', { y: 25, autoAlpha: 0, duration: 0.65 }, '-=0.65')
    .from('.hero-actions > *', { y: 18, autoAlpha: 0, duration: 0.5, stagger: 0.1 }, '-=0.38')
    .from('.hero-visual', { scale: 0.88, autoAlpha: 0, duration: 1.2, ease: 'power2.out' }, 0.35)
    .from('.hero-visual .node', { scale: 0.7, autoAlpha: 0, stagger: 0.1, duration: 0.5 }, '-=0.55')
    .from('.hero-bottom', { autoAlpha: 0, duration: 0.5 }, '-=0.3');

  gsap.to('.visual-core', { boxShadow: '0 0 0 24px rgba(211,255,100,.055), 0 0 100px rgba(211,255,100,.19), inset 0 0 45px rgba(211,255,100,.17)', duration: 2.7, ease: 'sine.inOut', repeat: -1, yoyo: true });
  gsap.to('.orbit-outer', { rotation: 360, duration: 90, ease: 'none', repeat: -1 });
  gsap.to('.orbit-mid', { rotation: -360, duration: 70, ease: 'none', repeat: -1 });

  gsap.utils.toArray('.reveal').forEach((element) => {
    gsap.from(element, {
      y: 45,
      autoAlpha: 0,
      duration: 0.85,
      ease: 'power2.out',
      scrollTrigger: { trigger: element, start: 'top 88%', once: true }
    });
  });

  const flow = document.querySelector('.system-flow');
  if (flow) {
    gsap.from('.flow-card .flow-icon', {
      y: 22, autoAlpha: 0, duration: 0.7, stagger: 0.14,
      scrollTrigger: { trigger: flow, start: 'top 72%', once: true }
    });
  }

  const visual = document.querySelector('.hero-visual');
  if (visual && window.matchMedia('(pointer: fine)').matches) {
    const moveX = gsap.quickTo(visual, 'x', { duration: 0.9, ease: 'power2.out' });
    const moveY = gsap.quickTo(visual, 'y', { duration: 0.9, ease: 'power2.out' });
    document.querySelector('.hero').addEventListener('pointermove', (event) => {
      const x = (event.clientX / window.innerWidth - 0.5) * 14;
      const y = (event.clientY / window.innerHeight - 0.5) * 14;
      moveX(x);
      moveY(y);
    });
  }
})();
