# -*- coding: utf-8 -*-
"""Génère le site statique depuis content.py + data/prix.json.

Usage: python3 build.py   (puis: git add -A && git commit && git push)
Pour rafraîchir les prix : modifier data/prix.json, changer la date, relancer.
"""
import json, os, re, urllib.parse, datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SITE = None
PAGES = None

AMAZON_HOST = "https://www.amazon.fr/s"
AMAZON_TAG = "tmbtpstudio-21"   # store ID Amazon Partenaire (compte non créé à ce jour : les liens ouvrent la bonne page mais ne créditent personne)

FAMILY_LABEL = {
    "capsules": "Capsules",
    "manuelle": "Expresso manuelle",
    "grain": "À grain",
}

def load():
    global SITE, PAGES
    import importlib, content
    importlib.reload(content)
    SITE, PAGES = content.SITE, content.PAGES
    with open(os.path.join(BASE_DIR, "data", "prix.json"), encoding="utf-8") as f:
        return json.load(f)

def mad(v):
    return f"{v:,}".replace(",", "\u202f") + " DH"

def amz_link(query, label):
    q = urllib.parse.quote_plus(query)
    url = f"{AMAZON_HOST}?k={q}&tag={AMAZON_TAG}"
    return (f'<a class="cta" href="{url}" rel="nofollow sponsored noopener" '
            f'target="_blank">{label}</a>')

def expand_amz(html):
    return re.sub(r"\[\[amz:([^|\]]+)\|([^\]]+)\]\]",
                  lambda m: amz_link(m.group(1).strip(), m.group(2).strip()), html)

def table_familles(data):
    fam = {}
    for m in data["machines"]:
        f = m["famille"]
        fam.setdefault(f, []).append(m["prix"])
    rows = []
    for key in ("capsules", "manuelle", "grain"):
        prices = sorted(fam.get(key, []))
        if not prices:
            continue
        lo, hi = prices[0], prices[-1]
        rows.append(
            f"<tr><td><strong>{FAMILY_LABEL[key]}</strong></td>"
            f"<td class=\"num\">{mad(lo)}</td>"
            f"<td class=\"num\">{mad(hi)}</td>"
            f"<td>{ {'capsules':'Prix d’achat bas, coût par tasse élevé','manuelle':'Le meilleur compromis pour 2 à 3 tasses par jour','grain':'Coût par tasse le plus bas, entretien à suivre'}[key] }</td></tr>")
    return ('<table><caption>Machines relevées au Maroc le %s. '
            'Détail et sources sur la page <a href="/guides/prix-machines-a-cafe-maroc.html">relevé de prix</a>.</caption>'
            '<thead><tr><th>Famille</th><th class="num">À partir de</th><th class="num">Jusqu\'à</th><th>Pour qui</th></tr></thead>'
            '<tbody>%s</tbody></table>') % (data["releve"], "".join(rows))

def table_prix(data):
    rows = []
    for m in sorted(data["machines"], key=lambda x: ({"capsules":0,"manuelle":1,"grain":2}[x["famille"]], x["prix"])):
        rows.append(
            f'<tr><td>{m["modele"]}</td><td>{FAMILY_LABEL[m["famille"]]}</td>'
            f'<td class="num">{mad(m["prix"])}</td><td>{m["enseigne"]}</td>'
            f'<td class="num">{m["releve"]}</td></tr>')
    return ('<table><caption>%s</caption><thead><tr><th>Modèle</th><th>Famille</th>'
            '<th class="num">Prix</th><th>Enseigne</th><th class="num">Relevé le</th></tr></thead>'
            '<tbody>%s</tbody></table>') % (data["note"], "".join(rows))

HEAD = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{base}{path}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{sitename}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{base}{path}">
<meta property="og:locale" content="fr_MA">
<meta name="twitter:card" content="summary">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%239c4a1f'/%3E%3Ctext x='16' y='23' font-size='18' text-anchor='middle' fill='%23faf7f2' font-family='Georgia'%3EC%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site"><div class="wrap">
  <a class="brand" href="/">Café<span>Maison</span></a>
  <nav class="site">
    <a href="/guides/quelle-machine-a-cafe-choisir-maroc.html">Choisir</a>
    <a href="/guides/prix-machines-a-cafe-maroc.html">Prix</a>
    <a href="/guides/capsules-ou-grains-cout-par-tasse.html">Coût par tasse</a>
    <a href="/guides/entretien-machine-a-cafe-grain.html">Entretien</a>
    <a href="/guides/acheter-machine-a-cafe-maroc.html">Acheter</a>
  </nav>
</div></header>
<main><div class="wrap">
"""

FOOT = """</div></main>
<footer class="site"><div class="wrap">
  <p><strong>{sitename}</strong> — {tagline}. Édition indépendante, Maroc.</p>
  <p>Les prix publiés sont relevés à la date indiquée sur des pages publiques de revendeurs marocains et peuvent avoir changé depuis. Ce site ne vend pas de machines.</p>
  <p>Aucune commission ne nous est versée aujourd'hui : les liens renvoient vers les revendeurs dont nous citons les prix, et aucun commerçant ne paie pour figurer dans un classement.</p>
  <p>Contact : <a href="mailto:{email}">{email}</a> · Dernière mise à jour : {today}</p>
</div></footer>
</body></html>
"""


NEXT_STEPS = {
  "guides/quelle-machine-a-cafe-choisir-maroc.html": [
    ("/guides/prix-machines-a-cafe-maroc.html", "le relevé de prix des machines au Maroc", "Avant de choisir un modèle, regardez ce qu'il coûte réellement chez les revendeurs marocains :"),
    ("/guides/capsules-ou-grains-cout-par-tasse.html", "le coût par tasse", "Si l'hésitation porte sur le budget du café plutôt que sur la machine, le calcul est ici :"),
  ],
  "guides/prix-machines-a-cafe-maroc.html": [
    ("/guides/quelle-machine-a-cafe-choisir-maroc.html", "quelle machine choisir selon votre usage", "Un prix ne veut rien dire sans usage : voici comment trancher entre les trois familles :"),
    ("/guides/acheter-machine-a-cafe-maroc.html", "la liste à vérifier avant de payer", "Et avant de commander, les sept points qui évitent un mauvais achat :"),
  ],
  "guides/capsules-ou-grains-cout-par-tasse.html": [
    ("/guides/quelle-machine-a-cafe-choisir-maroc.html", "le guide de choix par usage", "Le calcul dit quoi acheter, pas quel modèle : le guide de choix reprend la décision :"),
    ("/guides/entretien-machine-a-cafe-grain.html", "l'entretien d'une machine à grain", "Une machine à grain coûte aussi en entretien, et c'est ce qui décide de sa durée de vie :"),
  ],
  "guides/entretien-machine-a-cafe-grain.html": [
    ("/guides/acheter-machine-a-cafe-maroc.html", "les pièces détachées avant l'achat", "L'entretien ne sert à rien si les pièces sont introuvables au Maroc : c'est le premier point à vérifier avant d'acheter :"),
    ("/guides/quelle-machine-a-cafe-choisir-maroc.html", "le guide de choix", "Si l'entretien vous fait hésiter entre les familles de machines, reprenez la décision ici :"),
  ],
  "guides/acheter-machine-a-cafe-maroc.html": [
    ("/guides/prix-machines-a-cafe-maroc.html", "le relevé de prix", "Le prix que vous allez payer, comparé chez les revendeurs marocains :"),
    ("/guides/entretien-machine-a-cafe-grain.html", "ce qui casse en premier", "Et ce qui use la machine après l'achat, pour savoir ce que la garantie ne couvrira pas :"),
  ],
}

def next_steps(path):
    items = NEXT_STEPS.get(path.lstrip("/"))
    if not items:
        return ""
    rows = []
    for href, label, sentence in items:
        rows.append(f'<p>{sentence} <a href="{href}">{label}</a>.</p>')
    return ('<hr><div class="note"><strong>La suite logique</strong>'
            + "".join(rows) + '</div>')

def render(page, data, today):
    body = page["body"]
    body = body.replace("{prix_familles}", table_familles(data))
    body = body.replace("{prix_table}", table_prix(data))
    body = body.replace("{releve}", data["releve"])
    body = expand_amz(body)
    jsonld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Article" if page["path"] != "/" else "WebSite",
        "headline": page["h1"],
        "description": page["description"],
        "datePublished": "2026-12-22",
        "dateModified": "2026-12-22",
        "inLanguage": "fr-MA",
        "author": {"@type": "Organization", "name": SITE["name"]},
        "publisher": {"@type": "Organization", "name": SITE["name"]},
        "mainEntityOfPage": SITE["base"] + page["path"],
    }, ensure_ascii=False)
    head = HEAD.format(title=page["title"], description=page["description"],
                       base=SITE["base"], path=page["path"], sitename=SITE["name"],
                       jsonld=jsonld)
    meta = (f'<p class="kicker">{page["kicker"]}</p>\n<h1>{page["h1"]}</h1>\n'
            f'<p class="meta">Publié le {page["date"]} · Lecture {page["read"]} · '
            f'Prix en dirhams (MAD)</p>')
    foot = FOOT.format(sitename=SITE["name"], tagline=SITE["tagline"],
                       email=SITE["email"], today=today)
    return head + meta + body + next_steps(page["path"]) + foot

def write(rel, text):
    path = os.path.join(BASE_DIR, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)

def main():
    data = load()
    today = datetime.date.today().strftime("%d/%m/%Y")
    total = 0
    urls = []
    for page in PAGES:
        html = render(page, data, today)
        rel = page["path"].lstrip("/") or "index.html"
        total += write(rel, html)
        urls.append((SITE["base"] + page["path"], "2026-12-22"))
    # 404
    write("404.html", HEAD.format(title="Page introuvable — Café Maison",
          description="Cette page n'existe pas.", base=SITE["base"], path="/404.html",
          sitename=SITE["name"], jsonld="{}") +
          '<p class="kicker">Erreur 404</p><h1>Cette page n\'existe pas</h1>'
          '<p>Le lien est peut-être ancien. Revenez à <a href="/">l\'accueil</a> ou consultez '
          'le <a href="/guides/prix-machines-a-cafe-maroc.html">relevé de prix</a>.</p>' +
          FOOT.format(sitename=SITE["name"], tagline=SITE["tagline"], email=SITE["email"], today=today))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, d in urls:
        sm.append(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod><changefreq>weekly</changefreq>"
                  f"<priority>{'1.0' if u.endswith('/') else '0.8'}</priority></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE["base"])
    write("CNAME", SITE["domain"] + "\n")
    print(f"OK {len(PAGES)} pages, {total} octets de HTML, prix au {data['releve']}")

if __name__ == "__main__":
    main()
