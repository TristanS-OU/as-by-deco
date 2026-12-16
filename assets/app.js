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
