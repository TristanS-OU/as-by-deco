#!/usr/bin/env python3
"""Génère le site. Maquette : python3 build.py   |   Mise en ligne : python3 build.py DOMAINE=https://www.exemple.fr"""
import datetime, html, json, pathlib, re, sys
H = pathlib.Path(__file__).parent
sys.path.insert(0, str(H))
from contenu import ALTS, CONFIG as C, SERVICES
for a in sys.argv[1:]:
    k, _, v = a.partition("="); C[k] = v
DOM = C["DOMAINE"].rstrip("/")
SIZES = json.loads((H / "images/opt/sizes.json").read_text())
E = html.escape
V = str(int(max((H / "assets" / f).stat().st_mtime for f in ("style.css", "app.js"))))
DEVIS = "devis-gratuit.html"
S = {s["cle"]: s for s in SERVICES}
LIENS = {k: (s["fichier"], s["nom"], s["court"]) for k, s in S.items()} | {
 "realisations": ("realisations.html", "Réalisations", "Des projets terminés et des transformations avant / après."),
 "inspirations": ("inspirations.html", "Inspirations", "Des ambiances et des couleurs pour trouver votre style."),
 "accueil": ("./", "Accueil", "Les 7 prestations d'AS By Déco en un coup d'œil.")}

def lire():
    """textes.md -> {page: {titre, meta, h1, sec: [{t, c: [(type, valeur)], sous: [{t, c}]}]}}"""
    T, p, cible = {}, None, None
    for l in (H / "textes.md").read_text().split("\n"):
        l = l.strip()
        if l.startswith("@ ") and " = " not in l: p = T[l[2:]] = {"titre": "", "meta": "", "h1": "", "sec": []}; continue
        if not l or p is None: continue
        if l.startswith(("titre: ", "meta: ")): k, _, v = l.partition(": "); p[k] = v
        elif l.startswith("### "): cible = {"t": l[4:], "c": []}; p["sec"][-1]["sous"].append(cible)
        elif l.startswith("## "): cible = {"t": l[3:], "c": [], "sous": []}; p["sec"].append(cible)
        elif l.startswith("# "): p["h1"] = l[2:]
        elif l == "---": cible = p["sec"][-1]
        elif l.startswith("> "): cible["c"].append(("b", l[2:]))
        elif l.startswith("- "):
            if cible["c"] and cible["c"][-1][0] == "l": cible["c"][-1][1].append(l[2:])
            else: cible["c"].append(("l", [l[2:]]))
        else: cible["c"].append(("p", l))
    return T
T = lire()

def nb(t):  # espaces insécables françaises, hors balises
    return "".join(p if p.startswith("<") else re.sub(r" ([?!:;»])", "\u00a0\\1", p.replace("« ", "«\u00a0").replace("'", "’")) for p in re.split(r"(<[^>]+>)", t))

def img(n, sizes="100vw", eager=False, cls=""):
    s = SIZES[n]; ss = ", ".join(f"images/opt/{n}-{w}.webp {w}w" for w in s["widths"])
    mid = min(s["widths"], key=lambda w: abs(w - 960))
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="images/opt/{n}-{mid}.webp" srcset="{ss}" sizes="{sizes}" width="{s["w"]}" height="{s["h"]}" alt="{E(ALTS[n])}" {load}>'

ICON = {
 "tel": '<path d="M5 4h4l1.5 5L8 10.5a11 11 0 0 0 5.5 5.5L15 13.5l5 1.5v4a1 1 0 0 1-1 1A15 15 0 0 1 4 5a1 1 0 0 1 1-1Z"/>',
 "mail": '<path d="M4 6h16v12H4zM4 7l8 6 8-6"/>',
 "insta": '<rect x="4" y="4" width="16" height="16" rx="4"/><circle cx="12" cy="12" r="3.5"/><path d="M16.5 7.5h.01"/>',
 "menu": '<path d="M4 8h16M4 16h16"/>'}
ic = lambda n: f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICON[n]}</svg>'
tel = lambda cls="lien": f'<a class="{cls}" href="tel:{C["TEL_INT"]}">{ic("tel")}<span>{C["TEL"].replace(" ", chr(160))}</span></a>'
btn = lambda t="Demander un devis gratuit", q="": f'<a class="btn" href="{DEVIS}{q}">{t}</a>'

def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in items) + "</div>"

def ld(*o):
    return f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": list(o)}, ensure_ascii=False)}</script>'
def ld_faq(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in items]}
MARQUE = f'{C["NOM"]} – {C["MARQUE"]}'
ID, MOI = f"{DOM}/#entreprise", f"{DOM}/#anne-sophie-oger"
PERS = {"@type": "Person", "@id": MOI, "name": C["NOM"], "jobTitle": C["METIER"], "worksFor": {"@id": ID}, "sameAs": [C["INSTAGRAM"]]}
BIZ = {"@type": "ProfessionalService", "@id": ID, "name": MARQUE, "alternateName": [C["MARQUE"], "asbydeco"], "description": T["accueil"]["meta"],
       "telephone": C["TEL_INT"], "email": C["EMAIL"], "sameAs": [C["INSTAGRAM"]],
       "address": {"@type": "PostalAddress", "addressLocality": "Toulouse", "addressRegion": "Occitanie", "addressCountry": "FR"},
       "areaServed": {"@type": "City", "name": "Toulouse"}, "founder": {"@id": MOI},
       "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Prestations", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["nom"]}} for s in SERVICES]}}
if DOM: BIZ |= {"url": DOM + "/", "image": DOM + "/assets/partage.jpg", "logo": DOM + "/assets/logo.png"}; PERS |= {"url": DOM + "/a-propos.html"}
def ld_fil(nom):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Accueil", **({"item": DOM + "/"} if DOM else {})}, {"@type": "ListItem", "position": 2, "name": nom}]}

def crumbs(*items):
    li = '<li><a href="./">Accueil</a></li>' + "".join(f'<li><a href="{f}">{E(n)}</a></li>' if f else f'<li aria-current="page">{E(n)}</li>' for n, f in items)
    return f'<nav class="fil" aria-label="Fil d\'Ariane"><ol>{li}</ol></nav>'

def page(fichier, titre, meta, corps, data=(), index=True):
    cur = lambda f: ' aria-current="page"' if f == fichier else ""
    serv = "".join(f'<li><a href="{s["fichier"]}"{cur(s["fichier"])}>{s["nom"]}</a></li>' for s in SERVICES)
    path = "" if fichier == "index.html" else fichier
    seo = (f'<link rel="canonical" href="{DOM}/{path}"><meta property="og:url" content="{DOM}/{path}"><meta property="og:image" content="{DOM}/assets/partage.jpg">' if DOM else "")
    rob = "" if DOM and index else '<meta name="robots" content="noindex">'
    doc = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titre)}</title>
<meta name="description" content="{E(meta)}">{rob}{seo}
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:title" content="{E(titre)}"><meta property="og:description" content="{E(meta)}">
<meta name="theme-color" content="#1d3fae">
<link rel="icon" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="fonts/young-serif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css?v={V}">
<script>if(!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("anim")</script>
{ld(*data) if data else ""}
</head>
<body>
<a class="saut" href="#contenu">Aller au contenu</a>
<header class="tete"><div class="large tete-in">
<a class="marque" href="./" aria-label="Anne-Sophie Oger, AS By Déco, accueil"><img src="assets/logo.png" width="48" height="48" alt=""><span><b>Anne-Sophie Oger</b><small>AS By Déco</small></span></a>
<button class="burger" aria-expanded="false" aria-controls="menu">{ic("menu")}<span>Menu</span></button>
<nav id="menu" class="menu" aria-label="Navigation principale"><ul>
<li><a href="./"{cur("index.html")}>Accueil</a></li>
<li class="a-sous"><button class="sous-btn" aria-expanded="false" aria-controls="sous">Services</button><ul id="sous" class="sous">{serv}</ul></li>
<li><a href="realisations.html"{cur("realisations.html")}>Réalisations</a></li>
<li><a href="inspirations.html"{cur("inspirations.html")}>Inspirations</a></li>
<li><a href="a-propos.html"{cur("a-propos.html")}>À propos</a></li>
<li class="menu-tel">{tel()}</li>
<li><a class="btn btn-s" href="{DEVIS}"{cur(DEVIS)}>Demander un devis gratuit</a></li>
</ul></nav></div></header>
<main id="contenu">{nb(corps)}</main>
<footer class="pied"><div class="large pied-in">
<div><p class="pied-nom">Anne-Sophie Oger<br>AS By Déco</p><p>Décoratrice d’intérieur à Toulouse et dans ses environs, je vous accompagne dans vos projets de décoration, d’aménagement, de rangement et de valorisation de votre intérieur.</p><p>Premier rendez-vous à domicile et devis gratuit.</p></div>
<div><h2>Mes prestations</h2><ul>{serv.replace(">Terrasse et", ">Aménagement de terrasse et")}</ul></div>
<div><h2>Contact</h2><ul><li>{tel()}</li><li><a class="lien" href="mailto:{C["EMAIL"]}">{ic("mail")}<span>{C["EMAIL"]}</span></a></li><li><a class="lien" href="{C["INSTAGRAM"]}" rel="noopener">{ic("insta")}<span>@asbydeco</span></a></li><li>Zone d’intervention : Toulouse et ses environs.</li></ul></div>
</div><div class="large pied-bas"><span>© {datetime.date.today().year} Anne-Sophie Oger, AS By Déco</span><a href="mentions-legales.html">Mentions légales et confidentialité</a></div></footer>
{"" if fichier in (DEVIS, "404.html") else f'<div class="m-devis">{btn()}<a class="m-tel" href="tel:{C["TEL_INT"]}" aria-label="Appeler le {C["TEL"]}">{ic("tel")}</a></div>'}
<script src="assets/app.js?v={V}" defer></script>
</body></html>'''
    (H / fichier).write_text(doc)
    if index: PAGES.append((path, titre, meta))
PAGES = []

# ---------- Blocs
CIBLES = {"Découvrir mon parcours": "a-propos.html", "Voir toutes mes réalisations": "realisations.html", "Voir les réalisations": "realisations.html", "Voir les inspirations": "inspirations.html",
 "Découvrir le conseil déco": "conseil", "Découvrir la décoration d'intérieur": "decoration", "Découvrir la décoration": "decoration", "Découvrir le rangement et le désencombrement": "rangement",
 "Découvrir le rangement": "rangement", "Découvrir la réorganisation intérieure": "reorganisation", "Découvrir la décoration événementielle": "evenements", "Découvrir le home staging": "home-staging",
 "Découvrir l'aménagement de terrasse et balcon": "terrasse", "Découvrir la terrasse et le balcon": "terrasse"}
lien = lambda b: S[CIBLES[b]]["fichier"] if CIBLES[b] in S else CIBLES[b]
MAIL = lambda cls="lien": f'<a class="{cls}" href="mailto:{C["EMAIL"]}">{ic("mail")}<span>{C["EMAIL"]}</span></a>'
INSTA = lambda cls="lien": f'<a class="{cls}" href="{C["INSTAGRAM"]}" rel="noopener">{ic("insta")}<span>@asbydeco</span></a>'

def corps(c):  # paragraphes, listes et liens ; les boutons de devis sont placés par les gabarits
    o = ""
    for k, v in c:
        if k == "p": o += f'<p class="asso">{v}</p>' if v.startswith("Prestation associée") else f"<p>{v}</p>"
        elif k == "l": o += f'<ul class="liste{" l2" if len(v) > 5 else ""}">' + "".join("<li>" + re.sub(r"^([^:]{3,40}) : ", r"<b>\1</b> : ", x) + "</li>" for x in v) + "</ul>"
        elif v in CIBLES: o += f'<p><a class="suite" href="{lien(v)}">{v}</a></p>'
    return o
txt = lambda s: " ".join(" ".join(v) if k == "l" else v for k, v in s["c"] if k != "b")
fig = lambda n, sizes="(max-width:700px) 92vw, 400px": f'<figure class="coupe">{img(n, sizes)}</figure>'
def fq(s): return [(q["t"], txt(q)) for q in s["sous"]]

def cote(s, fond=False):  # titre à gauche, texte à droite
    return f'<section class="sec{" fond" if fond else ""}"><div class="large deux"><h2>{s["t"]}</h2><div class="cote">{corps(s["c"])}</div></div></section>'
def colonnes(ss):
    return f'<section class="sec large blocs n{len(ss)}">' + "".join(f'<div><h2>{s["t"]}</h2>{corps(s["c"])}</div>' for s in ss) + "</section>"
def grille(s, cls):
    tag = "ol" if "etapes" in cls else "ul"
    return f'<section class="sec large"><div class="sec-tete"><h2>{s["t"]}</h2>{corps(s["c"])}</div><{tag} class="{cls} n{len(s["sous"])}">' + "".join(f'<li><h3>{x["t"]}</h3>{corps(x["c"])}</li>' for x in s["sous"]) + f"</{tag}></section>"
def paire(avant, apres, s, inv=False, niveau="h3"):
    return f'''<div class="paire{" inv" if inv else ""}"><div class="paire-photos">
<figure class="av coupe">{img(avant, "(max-width:800px) 42vw, 320px")}<figcaption>Avant</figcaption></figure>
<figure class="ap coupe">{img(apres, "(max-width:800px) 56vw, 440px")}<figcaption>Après</figcaption></figure></div>
<div class="paire-txt"><{niveau}>{s["t"]}</{niveau}>{corps(s["c"])}</div></div>'''
def solo(s, n, inv=False):
    return f'<section class="sec fond"><div class="large"><div class="paire{" inv" if inv else ""}"><div class="solo coupe">{img(n, "(max-width:800px) 90vw, 480px")}</div><div class="paire-txt"><h2>{s["t"]}</h2>{corps(s["c"])}</div></div></div></section>'
def questions(s):
    return f'<section class="sec large deux"><div class="sec-tete"><h2>{s["t"]}</h2></div>{faq_html(fq(s))}</section>'
def fin(s, q="", insta=False, mail=False):
    b = next(v for k, v in s["c"] if k == "b")
    return f'''<section class="bande fin"><div class="large fin-in"><div><h2>{s["t"]}</h2>{corps([x for x in s["c"] if x[0] != "b"])}</div>
<div class="fin-cta">{btn(b, q)}{tel("lien lien-clair")}{MAIL("lien lien-clair") if mail else ""}{INSTA("lien lien-clair") if insta else ""}<p>Premier rendez-vous à domicile, devis gratuit</p></div></div></section>'''
def aussi(cles):
    return '<section class="sec large serre"><h2 class="h-petit">À découvrir aussi</h2><ul class="autres">' + "".join('<li><a href="{}"><b>{}</b><span>{}</span></a></li>'.format(*LIENS[k]) for k in cles) + "</ul></section>"
def tete(p, s, photo, q="", amb=False):  # haut de page : h1, premier paragraphe, photo ; puis la suite du texte
    c = [x for x in s["c"] if x[0] != "b"]
    return f'''<section class="large p-hero"><div class="p-hero-txt"><h1>{p["h1"]}</h1><p class="chapo">{c[0][1]}</p><div class="actions">{btn(q=q)}{tel()}</div></div>
<figure class="p-hero-photo"><div class="coupe">{img(photo, "(max-width:900px) 92vw, 560px", True)}</div>{"<figcaption>Image d'ambiance</figcaption>" if amb else ""}</figure></section>
{cote(s | {"c": c[1:]}, True)}'''
def tete_simple(p, s):
    return f'<div class="large p-tete"><h1>{p["h1"]}</h1><p class="chapo">{s["c"][0][1]}</p></div>{cote(s | {"c": s["c"][1:]}, True)}'

HALLO = ("cheminee-restaurant-avant-decoration", "decoration-halloween-restaurant-castelginest")
TABLE = ("table-bois-avant-remise-en-etat", "table-bois-relooking-decoration-interieur")

# ---------- Accueil
ATOUTS = ("Premier rendez-vous à domicile", "Devis gratuit", "Tous les styles", "Toulouse et ses environs", "Vos meubles ont leur place", "Petits et grands espaces", "Particuliers, restaurants et commerces")
def defile():  # bandeau défilant ; la copie sert à la boucle et n'est pas lue par les lecteurs d'écran
    li = "".join(f"<li>{a}</li>" for a in ATOUTS)
    return f'<div class="defile"><div class="defile-in"><ul>{li}</ul><ul aria-hidden="true">{li}</ul></div><button class="defile-b" type="button" aria-label="Arrêter le défilement"><span></span></button></div>'
p = T["accueil"]; ouv, bien, prest, av, insp, et, zone, faq, clo = p["sec"]
sans_b = lambda c: [x for x in c if x[0] != "b"]
def tuile(s, x):
    b = next(v for k, v in x["c"] if k == "b")
    plus = f'<div class="car car-plus"><div class="car-in">{img("table-ete-sous-tonnelle", "420px")}</div></div>' if s["cle"] == "terrasse" else ""
    return f'''<li class="duo"><div class="car"><div class="car-in">{img(s["photo"], "(max-width:600px) 92vw, (max-width:1040px) 50vw, 420px")}</div></div>
<div class="car"><a class="car-in car-txt" href="{lien(b)}"><h3>{x["t"]}</h3>{corps(sans_b(x["c"]))}<span class="voir">{b}</span></a></div>{plus}</li>'''
page("index.html", p["titre"], p["meta"], f'''<section class="hero"><div class="hero-photo"><div class="tri">{"".join(f'<div>{img(n, "(max-width:900px) 45vw, 34vw", True)}</div>' for n in ("ambiance-chambre-beige-lin", "ambiance-entree-console-bois", "ambiance-salon-blanc-tableau-colore"))}</div><span class="credit">Image d’ambiance</span></div>
<div class="large"><div class="hero-txt"><h1>{p["h1"]}</h1><p>{ouv["c"][0][1]}</p>
<div class="actions">{btn()}{tel("lien lien-clair")}</div><ul class="atouts"><li>Premier rendez-vous à domicile</li><li>Devis gratuit</li></ul></div></div></section>
<section class="sec large"><div class="sec-tete"><h2>{prest["t"]}</h2>{corps(prest["c"])}</div>
<ul class="sol">{"".join(tuile(s, x) for s, x in zip(SERVICES, prest["sous"]))}</ul></section>
{defile()}
{cote(ouv | {"c": ouv["c"][1:]}, True)}
<section class="sec intro large"><div class="coupe intro-photo">{img("anne-sophie-oger-decoratrice-interieur", "(max-width:800px) 80vw, 480px")}</div>
<div class="intro-txt"><h2>{bien["t"]}</h2>{corps(bien["c"])}</div></section>
<section class="sec fond"><div class="large"><div class="sec-tete"><h2>{av["t"]}</h2>{corps(av["c"][:2])}</div>
{paire(*HALLO, av["sous"][0])}{paire(*TABLE, av["sous"][1], inv=True)}<div class="av-fin">{corps(av["c"][2:])}</div></div></section>
<section class="sec large"><div class="sec-tete"><h2>{insp["t"]}</h2>{corps(sans_b(insp["c"]))}</div>
<div class="trio amb amb3">{"".join(map(fig, ("amenagement-decoration-terrasse", "decoration-console-miroir-dore", "buffet-vert-campagne-chic")))}</div><div class="apres-trio">{corps([x for x in insp["c"] if x[0] == "b"])}</div></section>
<div class="serre-haut">{grille(et, "etapes suite-etapes")}</div>
{cote(zone, True)}{questions(faq)}{fin(clo, mail=True)}''', [BIZ, PERS, ld_faq(fq(faq))])

# ---------- Prestations : l'ordre des sections suit textes.md
def milieu(cle, s):
    if cle == "conseil": return cote(s[0]) + f'<div class="serre-haut">{colonnes(s[1:3])}</div>'
    if cle == "decoration": return grille(s[0], "etapes") + f'<div class="serre-haut">{cote(s[1])}</div><section class="sec fond"><div class="large">{paire(*TABLE, s[2], niveau="h2")}</div></section>'
    if cle == "rangement": return cote(s[0]) + f'<div class="serre-haut">{cote(s[1])}</div>' + solo(s[2], "rangement-dressing-organisation") + cote(s[3])
    if cle == "reorganisation": return cote(s[0]) + f'<div class="serre-haut">{colonnes(s[1:4])}</div>'
    if cle == "evenements": return grille(s[0], "points") + f'<section class="sec fond"><div class="large">{paire(*HALLO, s[1], niveau="h2")}</div></section>' + cote(s[2]) + '<div class="large bas"><div class="trio">' + "".join(map(fig, ("decoration-baby-shower-salle-ballons", "decoration-baby-shower-buffet", "decoration-baby-shower-macarons"))) + "</div></div>"
    if cle == "home-staging": return grille(s[0], "etapes suite-etapes") + '<div class="large bas"><div class="trio haut">' + "".join(map(fig, ("cuisine-ouverte-jardin-table-bois", "entree-sol-bois-suspensions", "douche-carrelage-bleu"))) + f'</div></div><div class="serre-haut">{colonnes(s[1:3])}</div>'
    return grille(s[0], "points") + solo(s[1], "table-ete-sous-tonnelle", True) + cote(s[2])
AMB = ("decoration-console-bleu-blanc", "decoration-salle-a-manger-rose", "rangement-placard-paniers-boites", "amenagement-decoration-terrasse")
for s in SERVICES:
    p = T[s["cle"]]; x = p["sec"]; q = "?projet=" + s["cle"]
    page(s["fichier"], p["titre"], p["meta"], crumbs((s["nom"], "")) + tete(p, x[0], s["photo"], q, s["photo"] in AMB) + milieu(s["cle"], x[1:-2]) + questions(x[-2]) + aussi(s["liens"]) + fin(x[-1], q),
     [{"@type": "Service", "name": s["nom"], "serviceType": s["nom"], "description": p["meta"], "areaServed": {"@type": "City", "name": "Toulouse"}, "provider": {"@id": ID}}, BIZ, PERS, ld_faq(fq(x[-2])), ld_fil(s["nom"])])

# ---------- Réalisations et inspirations
def projet(s, photos, cls):
    return f'<section class="projet large"><div class="projet-txt"><h2>{s["t"]}</h2>{corps(s["c"])}</div><div class="{cls}">' + "".join(map(fig, photos)) + "</div></section>"
p = T["realisations"]; x = p["sec"]
page("realisations.html", p["titre"], p["meta"], crumbs(("Réalisations", "")) + tete_simple(p, x[0]).replace("@asbydeco", f'<a href="{C["INSTAGRAM"]}" rel="noopener">@asbydeco</a>')
 + projet(x[1], ("decoration-cuisine-verte-bois", "cuisine-ouverte-jardin-table-bois", "entree-sol-bois-suspensions", "douche-carrelage-bleu"), "trio haut quatre")
 + f'<div class="sec fond"><div class="large">{paire(*HALLO, x[2], niveau="h2")}{paire(*TABLE, x[3], True, "h2")}</div></div>'
 + projet(x[4], ("decoration-baby-shower-salle-ballons", "decoration-baby-shower-rose-vert", "decoration-baby-shower-buffet", "decoration-baby-shower-macarons"), "trio quatre")
 + projet(x[5], ("decoration-etagere-bleue", "decoration-halloween-cheminee-marbre"), "trio mixte") + fin(x[6], insta=True), [BIZ, PERS, ld_fil("Réalisations")])
p = T["inspirations"]; x = p["sec"]
PHOTOS = [("inspiration-decoration-mediterraneenne", "amenagement-decoration-terrasse", "table-ete-sous-tonnelle"), ("decoration-console-bleu-blanc", "decoration-etagere-bleue", "verre-bleu-pichet-motifs"),
 ("decoration-salle-a-manger-rose", "salle-a-manger-rose-cuivre-fleurs"), ("buffet-vert-campagne-chic", "decoration-console-miroir-dore"), ("rangement-dressing-organisation", "rangement-placard-paniers-boites")]
page("inspirations.html", p["titre"], p["meta"], (crumbs(("Inspirations", "")) + tete_simple(p, x[0])).replace("page Réalisations", 'page <a href="realisations.html">Réalisations</a>')
 + "".join(projet(s, f, f"trio amb amb{len(f)}") for s, f in zip(x[1:6], PHOTOS)) + fin(x[6]), [BIZ, PERS, ld_fil("Inspirations")])

# ---------- À propos
p = T["a-propos"]; x = p["sec"]
plus = corps(x[2]["c"])
for a, (_, v) in zip(SERVICES, [("", v) for v in next(v for k, v in x[2]["c"] if k == "l")]): plus = plus.replace(f"<li>{v}</li>", f'<li><a href="{a["fichier"]}">{v.rstrip(".")}</a></li>')
page("a-propos.html", p["titre"], p["meta"], crumbs(("À propos", "")) + tete(p, x[0], "anne-sophie-oger-decoratrice-interieur") + cote(x[1])
 + f'<div class="serre-haut"><section class="sec large deux"><h2>{x[2]["t"]}</h2><div class="cote">{plus}</div></section></div>' + cote(x[3], True) + f'<div class="haut">{aussi(["accueil", "realisations"])}</div>' + fin(x[4], insta=True, mail=True), [PERS, BIZ, ld_fil("À propos")])

# ---------- Devis
opts = "".join(f'<option value="{s["cle"]}">{s["nom"]}</option>' for s in SERVICES)
p = T["devis"]
page(DEVIS, p["titre"], p["meta"], f'''{crumbs(("Contact et devis gratuit", ""))}<div class="large contact"><div class="contact-txt"><h1>{p["h1"]}</h1><h2>{p["sec"][0]["t"]}</h2>{corps(p["sec"][0]["c"])}
<h2>Me contacter directement</h2><ul class="coord"><li>{tel()}</li><li>{MAIL()}</li><li>{INSTA()}</li></ul><p>Zone d'intervention : Toulouse et ses environs.</p></div>
<form id="devis" action="envoi.php" method="post" novalidate data-email="{C["EMAIL"]}"><h2>Formulaire de contact</h2>
<div id="erreurs" class="erreurs" role="alert" tabindex="-1" hidden></div>
<div class="champ"><label for="nom">Nom et prénom</label><input id="nom" name="nom" autocomplete="name" required maxlength="100"></div>
<div class="champs2"><div class="champ"><label for="email">Adresse e-mail</label><input id="email" name="email" type="email" autocomplete="email" required maxlength="150"></div>
<div class="champ"><label for="tel">Téléphone (facultatif)</label><input id="tel" name="tel" type="tel" autocomplete="tel" maxlength="30"></div></div>
<div class="champs2"><div class="champ"><label for="commune">Votre commune</label><input id="commune" name="commune" autocomplete="address-level2" required maxlength="100"></div>
<div class="champ"><label for="projet">Quel est votre projet ?</label><select id="projet" name="projet"><option value="a-definir">Je ne sais pas encore</option>{opts}</select></div></div>
<div class="champ"><label for="message">Votre message</label><textarea id="message" name="message" rows="6" required maxlength="4000" aria-describedby="aide-m"></textarea><small id="aide-m">La pièce concernée, ce que vous aimeriez changer, vos envies, votre budget si vous en avez un… Quelques lignes suffisent pour me présenter votre projet.</small></div>
<div class="piege" aria-hidden="true"><label for="site">Ne pas remplir</label><input id="site" name="site" tabindex="-1" autocomplete="off"></div>
<p class="rgpd">Vos informations sont utilisées uniquement pour répondre à votre demande. Consultez les <a href="mentions-legales.html#donnees">mentions légales et les informations relatives à la confidentialité</a> pour en savoir plus.</p>
<button class="btn" type="submit">Envoyer ma demande</button><p id="etat" class="etat" role="status"></p></form></div>''', [BIZ, PERS, ld_fil("Contact et devis gratuit")])

# ---------- Mentions légales
ac = lambda k, t: f"{t} : {E(C[k])}" if C[k] else f"<mark>{t} : à compléter</mark>"
p = T["mentions"]
page("mentions-legales.html", p["titre"], p["meta"], f'''{crumbs(("Mentions légales", ""))}<div class="large texte"><h1>{p["h1"]}</h1>
<h2>Éditrice du site</h2><p>Le présent site est édité par :</p><p>Anne-Sophie Oger<br>Nom commercial : {C["MARQUE"]}<br>{ac("STATUT", "Statut juridique")}<br>{ac("SIRET", "Numéro SIRET")}<br>{ac("ADRESSE", "Adresse professionnelle")}<br>Téléphone : {C["TEL"]}<br>E-mail : {C["EMAIL"]}</p><p>Directrice de la publication : Anne-Sophie Oger.</p>
<h2>Hébergement du site</h2><p>{ac("HEB_NOM", "Nom de l'hébergeur")}<br>{ac("HEB_ADRESSE", "Adresse de l'hébergeur")}<br>{ac("HEB_TEL", "Téléphone de l'hébergeur")}</p>
<h2>Propriété intellectuelle</h2><p>Les textes, photographies et éléments graphiques présents sur ce site sont protégés par le droit de la propriété intellectuelle, sauf mention contraire.</p><p>Ils ne peuvent pas être reproduits, utilisés ou diffusés sans autorisation préalable de leur titulaire.</p><p>Les photographies de la page Réalisations présentent des projets réalisés par Anne-Sophie Oger. Les autres visuels peuvent être des images d'ambiance utilisées à titre d'illustration.</p>
<h2 id="donnees">Données personnelles</h2><p>Le formulaire de contact permet de transmettre à Anne-Sophie Oger les informations nécessaires au traitement de votre demande : nom, coordonnées, commune et contenu du message.</p><p>Ces informations sont utilisées uniquement pour répondre à votre demande et échanger avec vous au sujet de votre projet.</p><p>Elles ne sont ni vendues ni transmises à des tiers.</p><p>Les données sont conservées au maximum trois ans après le dernier échange, sous réserve des obligations légales applicables.</p><p>Conformément à la réglementation relative à la protection des données personnelles, vous pouvez demander l'accès à vos données, leur rectification ou leur suppression en écrivant à : <a href="mailto:{C["EMAIL"]}">{C["EMAIL"]}</a></p><p>Vous pouvez également introduire une réclamation auprès de la CNIL : <a href="https://www.cnil.fr" rel="noopener">www.cnil.fr</a>.</p>
<h2>Cookies</h2><p>Ce site n'utilise ni cookie publicitaire ni outil de mesure d'audience.</p></div>''', index=False)
p = T["404"]; s = p["sec"][0]
page("404.html", p["titre"], s["t"], f'<div class="large texte"><h1>{p["h1"]}</h1><h2>{s["t"]}</h2>{corps(sans_b(s["c"]))}<div class="actions"><a class="btn" href="./">Retour à l\'accueil</a><a class="suite" href="{DEVIS}">Demander un devis gratuit</a>{tel()}</div></div>', index=False)

# ---------- Fichiers pour moteurs de recherche et IA
(H / "robots.txt").write_text("User-agent: *\nAllow: /\n" + (f"\nSitemap: {DOM}/sitemap.xml\n" if DOM else ""))
if DOM:
    d = datetime.date.today()
    (H / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{DOM}/{p}</loc><lastmod>{d}</lastmod></url>\n" for p, _, _ in PAGES) + "</urlset>\n")
b = (DOM + "/") if DOM else ""
(H / "llms.txt").write_text(f"# {MARQUE}, décoratrice d'intérieur à Toulouse\n\n> {BIZ['description']}\n\n- Téléphone : {C['TEL']}\n- E-mail : {C['EMAIL']}\n- Secteur : Toulouse et ses environs\n- Instagram : {C['INSTAGRAM']}\n\n## Pages\n\n" + "".join(f"- [{t}]({b}{p or 'index.html'}): {m}\n" for p, t, m in PAGES) + "\n## Questions fréquentes\n\n" + "".join(f"### {q}\n{r}\n\n" for q, r in fq(T["accueil"]["sec"][7])))
print(len(PAGES) + 2, "pages,", "indexables sur " + DOM if DOM else "maquette non indexée")
