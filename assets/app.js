(() => {
  const $ = s => document.querySelector(s);
  const bascule = (b, v) => b.setAttribute('aria-expanded', v);
  const burger = $('.burger'), menu = $('#menu'), sb = $('.sous-btn');
  burger.addEventListener('click', () => bascule(burger, menu.classList.toggle('ouvert')));
  sb.addEventListener('click', () => bascule(sb, sb.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('click', e => { if (!e.target.closest('.a-sous')) bascule(sb, false); });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (sb.getAttribute('aria-expanded') === 'true') { bascule(sb, false); sb.focus(); }
    else if (menu.classList.contains('ouvert')) { menu.classList.remove('ouvert'); bascule(burger, false); burger.focus(); }
  });

  // ---------- Animations (reprises du Gîte Spa Normandie)
  // html.anim est posé dans <head> sauf si le visiteur a réduit les animations sur son appareil
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const ANIM = document.documentElement.classList.contains('anim'), IO = 'IntersectionObserver' in window;
  const auDefil = fn => { let t = false; const f = () => { t = false; fn(); }; addEventListener('scroll', () => { if (!t) { t = true; requestAnimationFrame(f); } }, { passive: true }); addEventListener('resize', f); fn(); };

  // accueil : le titre arrive mot à mot
  const h1 = $('.hero h1');
  if (h1 && ANIM) {
    const mots = h1.textContent.split(/ +/);
    h1.replaceChildren(...mots.flatMap((m, i) => {
      const a = document.createElement('span'), b = document.createElement('span');
      a.className = 'w'; b.textContent = m; b.style.setProperty('--i', i); a.append(b);
      return i ? [' ', a] : [a];
    }));
    h1.classList.add('mots');
  }
  // accueil : la photo s'enfonce en perspective au défilement, le texte s'éloigne (grand écran seulement)
  const hero = $('.hero'), grand = matchMedia('(min-width:901px)');
  if (hero && ANIM) auDefil(() => {
    const im = $('.hero-photo .tri'), tx = $('.hero-txt');
    const p = grand.matches ? Math.min(Math.max(scrollY / hero.offsetHeight, 0), 1) : 0;
    im.style.transform = p ? `translate3d(0,${(p * 28).toFixed(2)}%,0) scale(${(1 + p * .16).toFixed(4)}) rotateX(${(p * 9).toFixed(2)}deg)` : '';
    tx.style.transform = p ? `translate3d(0,${(-p * 90).toFixed(1)}px,0)` : '';
    tx.style.opacity = p ? Math.max(1 - p * 1.5, 0).toFixed(3) : '';
  });
  // apparitions : les textes montent, les photos se dévoilent de bas en haut
  if (ANIM && IO) {
    const hors = e => !e.closest('.hero,.p-hero,.p-tete');
    const photos = $$('main .coupe, .sol div.car-in').filter(hors);
    const textes = $$('.sec h2, .sec-tete p, .cote > *, .intro-txt > p, .car-txt, .paire-txt > :not(h2), .projet-txt > *, .blocs > div > p, .points li, .faq details, .autres li, .av-fin, .bande h2, .bande p, .fin-cta > *').filter(hors);
    photos.forEach(e => e.classList.add('rv-img')); textes.forEach(e => e.classList.add('rv'));
    const o = new IntersectionObserver(es => {
      es.filter(e => e.isIntersecting).sort((a, b) => a.target.compareDocumentPosition(b.target) & 2 ? 1 : -1)
        .forEach((e, i) => { e.target.style.setProperty('--d', Math.min(i * .08, .48) + 's'); e.target.classList.add('vu'); o.unobserve(e.target); });
    }, { rootMargin: '0px 0px -8% 0px' });
    textes.forEach(e => o.observe(e));
    // une photo masquée par clip-path échappe à l'observateur : on se fie à sa position réelle
    let reste = photos;
    const devoile = () => {
      let i = 0;
      reste = reste.filter(e => {
        const r = e.getBoundingClientRect();
        if (r.top > innerHeight * .92 || r.bottom < 0) return true;
        e.style.setProperty('--d', Math.min(i++ * .08, .48) + 's'); e.classList.add('vu'); return false;
      });
    };
    auDefil(devoile); addEventListener('load', devoile);
    // les cabochons du sol se posent, les étapes se dessinent
    const u = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('vu'); u.unobserve(e.target); } }), { rootMargin: '0px 0px -12% 0px' });
    $$('.duo, .etapes').forEach(e => { e.classList.add('pose'); u.observe(e); });
  }
  // bandeau défilant : bouton pause
  const db = $('.defile-b');
  if (db) db.addEventListener('click', () => {
    const stop = db.parentNode.classList.toggle('stop');
    db.setAttribute('aria-label', stop ? 'Reprendre le défilement' : 'Arrêter le défilement');
  });
  // en-tête au défilement, barre de devis sur mobile
  const entete = $('.tete'), barre = $('.m-devis'), caches = new Set();
  const maj = () => { entete.classList.toggle('defile-tete', scrollY > 16); if (barre) barre.classList.toggle('vue', scrollY > innerHeight * .5 && !caches.size); };
  if (barre && IO) {
    const b = new IntersectionObserver(es => { es.forEach(e => caches[e.isIntersecting ? 'add' : 'delete'](e.target)); maj(); });
    $$('.hero .actions, .p-hero .actions, .bande, .pied').forEach(e => b.observe(e));
  }
  auDefil(maj);

  const f = $('#devis');
  if (!f) return;
  const p = new URLSearchParams(location.search).get('projet');
  if (p && [...f.projet.options].some(o => o.value === p)) f.projet.value = p;
  const msg = {
    nom: () => f.nom.value.trim() ? '' : 'Indiquez votre nom.',
    email: () => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim()) ? '' : 'Indiquez une adresse e-mail valide, par exemple nom@exemple.fr.',
    commune: () => f.commune.value.trim() ? '' : 'Indiquez votre commune.',
    message: () => f.message.value.trim().length > 9 ? '' : 'Décrivez votre projet en quelques mots.'
  };
  const verifie = n => {
    const c = f[n], t = msg[n](); let e = $('#err-' + n);
    if (!e) { e = document.createElement('p'); e.id = 'err-' + n; e.className = 'err'; c.after(e); c.setAttribute('aria-describedby', [c.getAttribute('aria-describedby'), e.id].filter(Boolean).join(' ')); }
    e.textContent = t; e.hidden = !t; t ? c.setAttribute('aria-invalid', 'true') : c.removeAttribute('aria-invalid');
    return t;
  };
  Object.keys(msg).forEach(n => f[n].addEventListener('blur', () => { if (f[n].value || f[n].hasAttribute('aria-invalid')) verifie(n); }));
  const boite = $('#erreurs'), etat = $('#etat'), bouton = f.querySelector('[type=submit]');
  f.addEventListener('submit', async ev => {
    ev.preventDefault(); etat.textContent = '';
    const ko = Object.keys(msg).map(n => [n, verifie(n)]).filter(x => x[1]);
    boite.hidden = !ko.length;
    if (ko.length) {
      boite.replaceChildren(Object.assign(document.createElement('b'), { textContent: 'À corriger avant l’envoi' }), document.createElement('ul'));
      ko.forEach(([n, t]) => { const li = document.createElement('li'); li.append(Object.assign(document.createElement('a'), { href: '#' + n, textContent: t })); boite.lastChild.append(li); });
      boite.focus(); return;
    }
    bouton.disabled = true; bouton.textContent = 'Envoi en cours';
    try {
      const r = await fetch(f.action, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } });
      const j = await r.json();
      if (!r.ok || !j.ok) throw 0;
      const d = document.createElement('div'); d.tabIndex = -1; d.setAttribute('role', 'status');
      d.append(Object.assign(document.createElement('h2'), { textContent: 'Votre demande est envoyée' }), Object.assign(document.createElement('p'), { textContent: 'Merci. Je vous recontacte pour fixer un premier rendez-vous.' }));
      f.replaceChildren(d); d.focus();
    } catch {
      const corps = `Nom : ${f.nom.value}\nTéléphone : ${f.tel.value}\nCommune : ${f.commune.value}\nProjet : ${f.projet.selectedOptions[0].text}\n\n${f.message.value}`;
      const a = Object.assign(document.createElement('a'), { textContent: 'Envoyez-le avec votre messagerie', href: `mailto:${f.dataset.email}?subject=${encodeURIComponent('Demande de devis')}&body=${encodeURIComponent(corps)}` });
      etat.replaceChildren('Le message n’est pas parti. ', a, ' ou appelez le 07 66 69 19 96.');
      bouton.disabled = false; bouton.textContent = 'Envoyer ma demande';
    }
  });
})();
