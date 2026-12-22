# -*- coding: utf-8 -*-
"""Contenu du site. Les prix viennent de data/prix.json (relevé daté)."""

SITE = {
    "name": "Café Maison",
    "tagline": "Machines à café au Maroc : guides, prix relevés, entretien",
    "domain": "cafe.tmbtpstudio.com",
    "base": "https://cafe.tmbtpstudio.com",
    "email": "hello@tmbtpstudio.com",
}

PAGES = []

# ---------------------------------------------------------------- ACCUEIL
PAGES.append(dict(
    slug="index.html",
    path="/",
    kicker="Guides d'achat",
    title="Machine à café au Maroc : quel modèle pour quel budget (2026)",
    h1="Choisir une machine à café au Maroc, sans se tromper de budget",
    description="Comparatifs et prix relevés en dirhams pour choisir une machine à café au Maroc : capsules, expresso manuelle ou machine à grain, entretien et où acheter.",
    date="22 décembre 2026",
    read="6 min",
    body="""
<p class="lede">Le prix affiché en vitrine ne dit presque rien du coût réel d'une machine à café. Ce qui compte, c'est le nombre de tasses que vous buvez par jour, le prix de ce que vous mettez dedans, et la facilité à trouver des pièces au Maroc. Ce site sert à trancher ces trois points avec des chiffres datés, en dirhams.</p>

<div class="cards">
  <div class="card"><h3>Choisissez les capsules si…</h3><p>vous buvez une tasse par jour, ou seulement le week-end. La machine coûte 699 à 1 299 DH, la capsule 5 à 9 DH.</p></div>
  <div class="card"><h3>Choisissez une manuelle si…</h3><p>vous buvez deux à trois tasses et vous aimez le geste. À partir de 2 199 DH, et le café moulu reste bon marché.</p></div>
  <div class="card"><h3>Choisissez une machine à grain si…</h3><p>vous buvez quatre tasses et plus, ou vous êtes deux. À partir de 4 999 DH, mais la tasse tombe à 1,76 DH.</p></div>
</div>

<div class="note">
<strong>Ce que vous trouverez ici</strong>
Des relevés de prix datés sur des boutiques marocaines, des guides qui comparent les trois familles de machines, et des pages d'entretien écrites pour l'eau calcaire du pays. Chaque prix porte sa date et son enseigne.
</div>

<h2>La question à se poser avant le budget</h2>
<p>Trois familles de machines se partagent le marché marocain, et elles ne coûtent pas la même chose à l'usage :</p>
{prix_familles}

<h2>Les guides</h2>
<div class="cards">
  <div class="card"><h3><a href="/guides/quelle-machine-a-cafe-choisir-maroc.html">Quelle machine choisir</a></h3><p>Capsules, manuelle ou à grain : la décision selon vos tasses par jour, votre budget et votre patience.</p></div>
  <div class="card"><h3><a href="/guides/prix-machines-a-cafe-maroc.html">Prix relevés au Maroc</a></h3><p>Treize modèles, leur prix en dirhams, l'enseigne et la date du relevé. Sans prix inventés.</p></div>
  <div class="card"><h3><a href="/guides/capsules-ou-grains-cout-par-tasse.html">Capsules ou grains</a></h3><p>Le calcul du coût par tasse et le nombre de tasses nécessaire pour rentabiliser une machine à grain.</p></div>
  <div class="card"><h3><a href="/guides/entretien-machine-a-cafe-grain.html">Entretien et pannes</a></h3><p>Ce qui casse en premier, à quelle fréquence détartrer, et ce que coûte une année sans entretien.</p></div>
  <div class="card"><h3><a href="/guides/acheter-machine-a-cafe-maroc.html">Acheter au Maroc</a></h3><p>Garantie, livraison, achat sur Amazon depuis le Maroc, pièces détachées : la liste à vérifier avant de payer.</p></div>
</div>

<h2>Dernier relevé de prix</h2>
<p>Notre relevé le plus récent date du <strong>{releve}</strong>. Il couvre les machines à capsules d'entrée de gamme, les expresso manuelles et les machines à grain vendues au Maroc. Les promotions changent vite : le prix d'une fiche peut bouger d'un jour à l'autre, c'est pourquoi chaque ligne porte sa date.</p>
<p><a href="/guides/prix-machines-a-cafe-maroc.html">Voir le relevé complet</a></p>

<h2>Comment nous travaillons</h2>
<ul>
  <li><strong>Prix datés.</strong> Chaque montant vient d'une page publique de revendeur marocain, lue à la date indiquée. Nous n'affichons pas de prix que nous n'avons pas vu.</li>
  <li><strong>Hypothèses visibles.</strong> Quand nous calculons un coût par tasse, les hypothèses (grammes de café, prix du paquet, nombre de tasses) sont écrites pour que vous puissiez les remplacer par les vôtres.</li>
  <li><strong>Liens.</strong> Les liens renvoient vers les pages des revendeurs dont nous citons les prix. Aucune commission ne nous est versée aujourd'hui, et aucun commerçant ne paie pour figurer dans un classement.</li>
</ul>
""",
))

# ---------------------------------------------------------------- GUIDE 1
PAGES.append(dict(
    slug="quelle-machine-a-cafe-choisir-maroc.html",
    path="/guides/quelle-machine-a-cafe-choisir-maroc.html",
    kicker="Guide d'achat",
    title="Quelle machine à café choisir au Maroc en 2026 : capsules, manuelle ou à grain",
    h1="Quelle machine à café choisir au Maroc ? Capsules, manuelle ou à grain",
    description="Comment choisir entre une machine à capsules, un expresso manuel et une machine à grain au Maroc, avec les prix relevés en dirhams et le coût d'usage de chaque famille.",
    date="22 décembre 2026",
    read="9 min",
    body="""
<p class="lede">La bonne machine n'est pas la plus chère ni la plus automatique : c'est celle dont le coût par tasse et les gestes quotidiens correspondent à votre façon de boire du café. Voici comment trancher en trois questions, avec les prix pratiqués au Maroc.</p>

<h2>1. Les trois familles, et ce qu'elles coûtent vraiment</h2>
{prix_familles}

<h3>Les machines à capsules</h3>
<p>Une Nespresso Essenza Mini se trouve à <strong>1 299 DH</strong> et une Dolce Gusto Piccolo à <strong>699 DH</strong> (relevés du {releve}). La machine coûte peu, la capsule coûte cher : c'est là que part le budget. L'avantage réel est la constance : aucune mouture à régler, aucune tasse ratée, un bouton.</p>
<p>Deux limites au Maroc. D'abord la disponibilité : les capsules Nespresso et Dolce Gusto se trouvent en grande surface et en ligne, mais les capsules compatibles de marque inconnue donnent des résultats très inégaux. Ensuite le volume de déchets, une capsule par tasse.</p>

<h3>Les expresso manuelles</h3>
<p>Une De'Longhi Dedica démarre à <strong>2 199 DH</strong> et monte à <strong>3 999 DH</strong> pour la version Maestro Plus (relevés du {releve}). Vous achetez du café moulu ou des dosettes ESE, vous tassez, vous extrayez. Le résultat peut être excellent, mais il dépend de vous : mouture, dose, tassage.</p>
<p>C'est la famille qui demande le plus d'apprentissage et qui pardonne le moins l'à-peu-près. Si vous achetez du café déjà moulu en supermarché, la mouture sera souvent trop grossière ou trop fine pour votre machine, et la tasse sera mauvaise. Prévoyez un moulin, ou achetez votre café moulu chez un torréfacteur qui règle la mouture pour votre modèle.</p>

<h3>Les machines à grain</h3>
<p>Une Magnifica S se trouve à <strong>4 999 DH</strong> et une Magnifica Start à <strong>7 999 DH</strong> (relevés du {releve}). La machine moud, dose et extrait. C'est l'achat le plus lourd et le plus rentable si vous buvez beaucoup de café : le prix du café en grains par tasse est sans comparaison avec celui d'une capsule.</p>
<p>Ce que vous payez en plus, c'est de l'entretien : détartrage régulier, nettoyage du groupe de brassage, et un broyeur qui reste la pièce la plus fragile de l'appareil. Voir notre page <a href="/guides/entretien-machine-a-cafe-grain.html">entretien et pannes</a>.</p>

<h2>2. Le nombre de tasses par jour décide pour vous</h2>
<table>
<caption>Repères de choix selon l'usage réel, pas selon le budget maximal.</caption>
<thead><tr><th>Votre usage</th><th>La famille qui convient</th><th>Pourquoi</th></tr></thead>
<tbody>
<tr><td>1 tasse par jour, surtout le matin</td><td>Capsules</td><td>Le prix d'achat bas compense le prix de la capsule. Peu de gestes, peu de nettoyage.</td></tr>
<tr><td>2 à 3 tasses, vous aimez le goût</td><td>Expresso manuelle</td><td>Le meilleur rapport qualité-prix au Maroc : machine à partir de 2 199 DH, café moulu bon marché.</td></tr>
<tr><td>4 tasses et plus, ou deux buveurs</td><td>Machine à grain</td><td>Le coût par tasse le plus bas, et l'entretien devient rentable dès la première année.</td></tr>
<tr><td>Vous recevez, vous faites des cappuccinos</td><td>Manuelle ou grain avec système lait</td><td>Vérifiez si la mousse de lait est automatique ou si la buse vapeur reste manuelle : c'est la vraie différence de prix.</td></tr>
</tbody>
</table>

<div class="note">
<strong>La règle qui évite le regret</strong>
Si vous hésitez entre deux budgets, prenez la famille du dessus avec une machine plus simple, plutôt que la famille du dessous avec un modèle haut de gamme. Une machine à grain d'entrée de gamme boit du café en grains et se répare ; une manuelle très chère reste une manuelle.
</div>

<h2>3. Trois profils, trois choix concrets</h2>

<h3>Budget serré, une tasse le matin</h3>
<p>Une machine à capsules compacte. La Dolce Gusto Piccolo à 699 DH ou la Krups Mini Me à 1 000 DH font le travail, et les capsules se trouvent partout au Maroc. Comptez le prix de la capsule dans votre budget mensuel avant d'acheter : c'est lui qui décide, pas la machine.</p>
<p><a class="cta" href="https://www.marjanemall.ma/p/cafetiere-a-dosette-de-longhi-piccolo-edg110-wb-0-8-l-15-bar-blanc-noir-del1738831851737" rel="noopener" target="_blank">Voir la fiche Dolce Gusto chez Marjane Mall</a></p>

<h3>Deux tasses par jour, goût d'espresso</h3>
<p>Une Dedica, à partir de 2 199 DH. Ajoutez un moulin à meules si vous achetez du grain : un bon moulin change plus la tasse qu'un changement de machine. Prévoyez aussi un détartrant, l'eau du réseau marocain étant souvent calcaire.</p>
<p><a class="cta" href="https://www.delonghi.ma/collections/machines-a-cafe" rel="noopener" target="_blank">Voir les Dedica chez De'Longhi Maroc</a> </p>

<h3>Famille ou bureau, quatre tasses et plus</h3>
<p>Une machine à grain, Magnifica S à 4 999 DH en entrée. Vérifiez trois choses avant de payer : la disponibilité des pièces (groupe de brassage, joints), la présence d'un service après-vente au Maroc, et le prix du café en grains près de chez vous.</p>
<p><a class="cta" href="https://www.delonghi.ma/collections/machines-a-cafe" rel="noopener" target="_blank">Voir les machines à grain chez De'Longhi Maroc</a></p>

<h2>Ce qu'il faut vérifier avant d'acheter au Maroc</h2>
<ul>
  <li><strong>La garantie.</strong> Les machines vendues par les enseignes marocaines affichent une garantie constructeur de deux ans, pièces et main-d'œuvre. Une machine importée hors circuit officiel n'aura souvent aucune garantie locale : c'est le premier point à demander par écrit.</li>
  <li><strong>La disponibilité des consommables.</strong> Capsules, filtres, détartrant, joints : vérifiez qu'ils se trouvent au Maroc avant de choisir une marque exotique.</li>
  <li><strong>La tension et la prise.</strong> Le Maroc est en 220-240 V, comme l'Europe. Une machine achetée aux États-Unis sera en 110 V et nécessitera un transformateur : à éviter.</li>
  <li><strong>Le prix de la promotion.</strong> Un prix barré n'est pas une référence. Comparez le prix du jour avec le prix affiché chez un autre revendeur, comme dans notre <a href="/guides/prix-machines-a-cafe-maroc.html">relevé de prix</a>.</li>
</ul>

<h2>Ce que nous ne recommandons pas</h2>
<ul>
  <li><strong>Une machine à grain premier prix sans service après-vente.</strong> Le broyeur et la pompe sont les pièces qui lâchent, et sans pièces disponibles la machine devient un objet décoratif.</li>
  <li><strong>Une manuelle haut de gamme avec du café moulu de supermarché.</strong> Vous payez une machine que votre café ne permet pas d'exploiter.</li>
  <li><strong>Un achat uniquement sur le prix barré.</strong> Les promotions tournent : le même modèle se retrouve au même prix quelques semaines plus tard.</li>
</ul>

<hr>
<p class="small">Prix relevés le {releve} sur des pages publiques de revendeurs marocains (delonghi.ma, Electroplus, Marjane Mall, Delicecafe, Nespresso Maroc, Mediazone). Ils peuvent avoir changé depuis. Les liens de cette page renvoient vers les revendeurs dont nous citons les prix ; aucune commission ne nous est versée aujourd'hui.</p>
""",
))

# ---------------------------------------------------------------- GUIDE 2
PAGES.append(dict(
    slug="prix-machines-a-cafe-maroc.html",
    path="/guides/prix-machines-a-cafe-maroc.html",
    kicker="Relevé de prix",
    title="Prix des machines à café au Maroc : relevé du 22 décembre 2026",
    h1="Prix des machines à café au Maroc : le relevé du 22 décembre 2026",
    description="Treize machines à café et leur prix en dirhams au Maroc, relevés le 22 décembre 2026 chez les revendeurs marocains, avec la famille, l'enseigne et la date de chaque relevé.",
    date="22 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Voici les prix que nous avons lus nous-mêmes, en dirhams, sur des pages publiques de revendeurs marocains. Chaque ligne porte l'enseigne et la date : un prix sans date ne vaut rien dans cette catégorie, où les promotions tournent toutes les quelques semaines.</p>

<h2>Le tableau</h2>
{prix_table}

<div class="note">
<strong>Comment lire ce tableau</strong>
Les prix sont ceux affichés au moment du relevé, en dirhams, sans frais de livraison. Deux lignes datent du 24 septembre 2026 : nous les gardons parce qu'elles donnent un point de comparaison utile sur des modèles que nous n'avons pas revus depuis, et la date est indiquée. Un prix plus ancien n'est pas un prix actuel.
</div>

<h2>Ce que les écarts racontent</h2>
<h3>Le même modèle ne coûte pas la même chose partout</h3>
<p>La Dedica EC685 apparaît à 2 199 DH chez un revendeur et la Dedica Style à 2 299 DH chez le fabricant : ce sont deux relevés à trois mois d'écart, et l'écart de 100 DH n'a rien de significatif. En revanche, sur les modèles d'entrée de gamme à capsules, les écarts entre enseignes atteignent 300 à 400 DH pour la même machine. Cela vaut la peine de comparer deux boutiques avant de commander.</p>

<h3>Les promotions sont permanentes</h3>
<p>Sur le site du fabricant, plusieurs modèles affichent un prix barré et une remise de 15 à 17 %. Ce n'est pas une erreur : les prix barrés sont des prix conseillés, et le prix remisé est celui pratiqué la plupart du temps. Ne considérez donc jamais le prix barré comme la valeur de la machine.</p>

<h3>Les fourchettes par famille</h3>
<table>
<caption>Fourchettes calculées à partir du relevé ci-dessus, en dirhams.</caption>
<thead><tr><th>Famille</th><th class="num">Entrée de gamme</th><th class="num">Milieu</th><th class="num">Haut</th></tr></thead>
<tbody>
<tr><td>Capsules</td><td class="num">699</td><td class="num">1 000 – 1 299</td><td class="num">1 299</td></tr>
<tr><td>Expresso manuelle</td><td class="num">2 199</td><td class="num">2 999 – 3 999</td><td class="num">5 999 – 8 999</td></tr>
<tr><td>À grain</td><td class="num">4 999</td><td class="num">7 999</td><td class="num">8 999 et plus</td></tr>
</tbody>
</table>

<div class="note">
<strong>D'où viennent ces prix, et où mènent nos liens</strong>
Chaque montant vient de la page publique du revendeur cité, lue à la date indiquée, et nos liens renvoient vers ce même revendeur : le prix que vous voyez ici est celui de la boutique où vous arrivez. Il peut avoir changé depuis le relevé, et une promotion peut avoir disparu. Pour un achat hors du Maroc, les prix sont en euros, la livraison internationale dépend de l'article et des frais d'importation peuvent s'ajouter : c'est traité dans <a href="/guides/acheter-machine-a-cafe-maroc.html">la page acheter au Maroc</a>.</div>

<h2>Ce que le prix de la machine ne comprend pas</h2>
<ul>
  <li><strong>Le café.</strong> C'est le poste le plus lourd sur trois ans, très au-dessus du prix de la machine dans le cas des capsules. Voir le <a href="/guides/capsules-ou-grains-cout-par-tasse.html">calcul du coût par tasse</a>.</li>
  <li><strong>Le moulin</strong>, si vous achetez une manuelle et du café en grains.</li>
  <li><strong>Le détartrant et les filtres.</strong> Comptez un détartrage tous les deux à quatre mois selon la dureté de l'eau et le nombre de tasses.</li>
  <li><strong>La livraison.</strong> Elle est souvent gratuite au-dessus d'un seuil, et facturée 15 à 40 DH en dessous selon l'enseigne.</li>
</ul>

<h2>Faut-il acheter sur Amazon depuis le Maroc ?</h2>
<p>Parfois, pour un modèle introuvable localement. Mais le calcul n'est pas seulement le prix : il faut ajouter la livraison internationale, les taxes éventuelles à l'importation, et accepter une garantie qui ne sera pas prise en charge par un service après-vente marocain. Pour une machine de 3 000 à 8 000 DH, c'est un risque à peser. Notre page <a href="/guides/acheter-machine-a-cafe-maroc.html">acheter au Maroc</a> détaille les points à vérifier.</p>
<p><a class="cta" href="https://www.delonghi.ma/collections/machines-a-cafe" rel="noopener" target="_blank">Voir le catalogue De'Longhi Maroc</a></p>

<hr>
<p class="small">Relevé effectué le {releve} sur les pages publiques de delonghi.ma, Electroplus, Marjane Mall, Delicecafe, Nespresso Maroc et Mediazone. Prix en dirhams, hors livraison. Ils peuvent avoir changé depuis la publication.</p>
""",
))

# ---------------------------------------------------------------- GUIDE 3
PAGES.append(dict(
    slug="capsules-ou-grains-cout-par-tasse.html",
    path="/guides/capsules-ou-grains-cout-par-tasse.html",
    kicker="Calcul",
    title="Capsules ou grains au Maroc : le coût réel par tasse",
    h1="Capsules ou grains : le coût réel par tasse, calculé",
    description="Combien coûte une tasse de café avec des capsules et avec du café en grains au Maroc, et combien de tasses faut-il pour rentabiliser une machine à grain.",
    date="22 décembre 2026",
    read="8 min",
    body="""
<p class="lede">Une machine à capsules coûte 700 à 1 300 DH, une machine à grain 5 000 à 8 000 DH. La première est donc « moins chère ». Sauf que le prix de la machine n'est qu'une partie de la dépense, et la plus petite. Voici le calcul, avec les hypothèses affichées pour que vous puissiez mettre vos propres prix.</p>

<h2>Les hypothèses</h2>
<table>
<caption>Nos hypothèses de calcul. Remplacez-les par vos prix réels : la conclusion change avec elles.</caption>
<thead><tr><th>Paramètre</th><th>Valeur retenue</th><th>Pourquoi</th></tr></thead>
<tbody>
<tr><td>Café par tasse</td><td>7 à 8 g</td><td>Dose standard d'un espresso simple ; une capsule contient 5 à 7 g.</td></tr>
<tr><td>Prix d'une capsule</td><td>5 / 7 / 9 DH</td><td>Trois scénarios, du compatible au capsule de marque. Ajustez selon vos achats.</td></tr>
<tr><td>Prix du café en grains</td><td>150 / 220 / 300 DH le kilo</td><td>Trois scénarios de qualité croissante.</td></tr>
<tr><td>Consommation</td><td>2 tasses par jour</td><td>Le cas le plus fréquent ; divisez ou multipliez pour votre cas.</td></tr>
<tr><td>Durée</td><td>3 ans</td><td>Durée de vie réaliste d'une machine entretenue.</td></tr>
</tbody>
</table>

<h2>Le coût d'une tasse</h2>
<table>
<caption>Coût du café seul, hors machine, hors lait et hors électricité.</caption>
<thead><tr><th>Ce que vous mettez dans la machine</th><th class="num">Coût par tasse</th><th class="num">Par an (2 tasses/jour)</th></tr></thead>
<tbody>
<tr><td>Capsule à 5 DH</td><td class="num">5,00 DH</td><td class="num">3 650 DH</td></tr>
<tr><td>Capsule à 7 DH</td><td class="num">7,00 DH</td><td class="num">5 110 DH</td></tr>
<tr><td>Capsule à 9 DH</td><td class="num">9,00 DH</td><td class="num">6 570 DH</td></tr>
<tr><td>Grains à 150 DH/kg (8 g)</td><td class="num">1,20 DH</td><td class="num">876 DH</td></tr>
<tr><td>Grains à 220 DH/kg (8 g)</td><td class="num">1,76 DH</td><td class="num">1 285 DH</td></tr>
<tr><td>Grains à 300 DH/kg (8 g)</td><td class="num">2,40 DH</td><td class="num">1 752 DH</td></tr>
</tbody>
</table>

<h2>Le total sur trois ans, machine comprise</h2>
<p>En prenant une machine à capsules à 1 299 DH et une machine à grain à 4 999 DH, sur 2 tasses par jour pendant 3 ans :</p>
<table>
<caption>Total sur 3 ans, café et machine. Le poste machine est celui du <a href="/guides/prix-machines-a-cafe-maroc.html">relevé du {releve}</a>.</caption>
<thead><tr><th>Scénario</th><th class="num">Machine</th><th class="num">Café sur 3 ans</th><th class="num">Total</th></tr></thead>
<tbody>
<tr><td>Capsules à 5 DH</td><td class="num">1 299</td><td class="num">10 950</td><td class="num">12 249 DH</td></tr>
<tr><td>Capsules à 7 DH</td><td class="num">1 299</td><td class="num">15 330</td><td class="num">16 629 DH</td></tr>
<tr><td>Capsules à 9 DH</td><td class="num">1 299</td><td class="num">19 710</td><td class="num">21 009 DH</td></tr>
<tr><td>Grains à 150 DH/kg</td><td class="num">4 999</td><td class="num">2 628</td><td class="num">7 627 DH</td></tr>
<tr><td>Grains à 220 DH/kg</td><td class="num">4 999</td><td class="num">3 855</td><td class="num">8 854 DH</td></tr>
<tr><td>Grains à 300 DH/kg</td><td class="num">4 999</td><td class="num">5 256</td><td class="num">10 255 DH</td></tr>
</tbody>
</table>

<div class="note">
<strong>Le point d'équilibre</strong>
Entre une machine à capsules à 1 299 DH et des capsules à 7 DH, et une machine à grain à 4 999 DH et des grains à 220 DH le kilo, l'écart d'achat est de 3 700 DH. L'économie par tasse est de 5,24 DH. Il faut donc environ <strong>706 tasses</strong> pour rembourser la différence, soit <strong>un peu moins d'un an</strong> à 2 tasses par jour. Après, chaque tasse coûte 1,76 DH au lieu de 7 DH.
</div>

<h2>Ce que le calcul ne dit pas</h2>
<ul>
  <li><strong>Le lait.</strong> Un cappuccino ou un latte consomme 100 à 200 ml de lait par tasse : selon les familles, la machine gère la mousse automatiquement ou vous demande de la faire à la buse. Ce poste peut dépasser le prix du café.</li>
  <li><strong>L'entretien.</strong> Une machine à grain demande un détartrage régulier, un nettoyage du groupe de brassage et parfois un remplacement de joints. Comptez quelques centaines de dirhams par an si vous le faites vous-même.</li>
  <li><strong>Le gaspillage.</strong> Avec des grains, on jette parfois une tasse ratée au début. Avec des capsules, on en consomme parfois une de plus par confort.</li>
  <li><strong>Le temps.</strong> Une capsule prend trente secondes, un espresso manuel trois à quatre minutes. Ce temps a un prix que ce tableau ne mesure pas.</li>
</ul>

<h2>Quand les capsules gagnent quand même</h2>
<p>Si vous buvez une seule tasse par jour, ou seulement le week-end, la machine à grain ne se rembourse pas avant longtemps, et l'entretien devient une corvée pour un appareil peu utilisé. Dans ce cas, une machine à capsules à 700–1 300 DH reste le choix rationnel. Le calcul change complètement à partir de deux tasses par jour régulières.</p>
<p><a class="cta" href="https://www.delonghi.ma/collections/machines-a-cafe" rel="noopener" target="_blank">Voir les machines à grain chez De'Longhi Maroc</a> </p>

<hr>
<p class="small">Calculs réalisés le {releve} à partir des prix du <a href="/guides/prix-machines-a-cafe-maroc.html">relevé de prix</a>. Les prix des capsules et du café sont des hypothèses affichées, pas des relevés : remplacez-les par les vôtres.</p>
""",
))

# ---------------------------------------------------------------- GUIDE 4
PAGES.append(dict(
    slug="entretien-machine-a-cafe-grain.html",
    path="/guides/entretien-machine-a-cafe-grain.html",
    kicker="Entretien",
    title="Entretien d'une machine à café : ce qui casse en premier au Maroc",
    h1="Entretien d'une machine à café : ce qui casse en premier",
    description="Détartrage, broyeur, groupe de brassage, joints : l'ordre réel des pannes sur une machine à café au Maroc, la fréquence d'entretien et ce qu'elle évite.",
    date="22 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Sur une machine à café, les pannes arrivent presque toujours dans le même ordre : le calcaire d'abord, le broyeur ensuite, les joints en dernier. Comprendre cet ordre permet d'éviter les réparations les plus chères avec deux gestes et un produit.</p>

<h2>1. Le calcaire, première cause de panne</h2>
<p>L'eau du réseau est calcaire dans une grande partie du Maroc, et c'est elle qui tue les machines : le tartre se dépose dans le circuit de chauffe, réduit le débit, fait forcer la pompe, et finit par bloquer la machine. Une machine qui « coule lentement » est une machine entartrée, pas une machine fatiguée.</p>
<p>Les signes qui ne trompent pas : un débit qui diminue, une température qui baisse, un bruit de pompe plus fort, un voyant de détartrage allumé, un café qui a un goût métallique.</p>
<table>
<caption>Fréquence de détartrage selon l'usage. L'eau en bouteille faiblement minéralisée réduit fortement la fréquence.</caption>
<thead><tr><th>Usage</th><th>Eau du robinet</th><th>Eau filtrée ou en bouteille</th></tr></thead>
<tbody>
<tr><td>1 à 2 tasses par jour</td><td>Tous les 2 à 3 mois</td><td>Tous les 6 mois</td></tr>
<tr><td>3 à 5 tasses par jour</td><td>Tous les 1 à 2 mois</td><td>Tous les 3 à 4 mois</td></tr>
<tr><td>Plus de 5 tasses par jour</td><td>Toutes les 3 à 4 semaines</td><td>Tous les 2 mois</td></tr>
</tbody>
</table>
<p>Le détartrant coûte peu, la réparation d'une pompe ou d'un bloc de chauffe coûte plusieurs centaines de dirhams, et parfois plus que la machine d'entrée de gamme. C'est le seul entretien dont l'oubli se paie comptant.</p>
<p></p>

<h2>2. Le broyeur, deuxième pièce fragile</h2>
<p>Sur une machine à grain, le broyeur travaille à chaque tasse. Trois choses l'abîment : les corps étrangers (un grain de café qui a gardé un petit caillou, un cure-dent tombé dans le bac), un réglage de mouture modifié machine en marche, et l'absence de nettoyage des meules.</p>
<ul>
  <li><strong>Ne changez jamais la finesse de mouture pendant que le broyeur tourne.</strong> Sur la plupart des machines, le réglage se fait à l'arrêt ou pendant la mouture selon le fabricant : lisez la notice, c'est la cause la plus fréquente de broyeur bloqué.</li>
  <li><strong>Nettoyez les meules</strong> avec les pastilles de nettoyage prévues, ou à la brosse selon le modèle, tous les deux à trois mois.</li>
  <li><strong>Vérifiez le bac à grains</strong> : un grain cassé ou un débris suffit à faire forcer le moteur.</li>
</ul>

<h2>3. Le groupe de brassage et les joints</h2>
<p>Sur une machine à grain, le groupe de brassage s'extrait et se rince à l'eau claire une fois par semaine. Ne le lavez pas au lave-vaisselle et ne le remontez pas mouillé. Les joints, eux, sèchent et durcissent : au bout de deux à trois ans, une petite fuite apparaît sous la machine ou le café coule moins bien. C'est une pièce peu chère, à condition qu'elle soit disponible au Maroc.</p>

<h2>Le calendrier d'entretien</h2>
<table>
<caption>Un entretien fait à ce rythme évite la majorité des pannes coûteuses.</caption>
<thead><tr><th>Fréquence</th><th>Ce qu'on fait</th></tr></thead>
<tbody>
<tr><td>Chaque jour</td><td>Vider le bac à capsules ou le tiroir à marc, rincer la buse vapeur après le lait.</td></tr>
<tr><td>Chaque semaine</td><td>Rincer le groupe de brassage, nettoyer le bac à grains, passer un chiffon sur la buse.</td></tr>
<tr><td>Chaque mois</td><td>Nettoyer les meules ou passer les pastilles, vérifier le niveau d'eau et les filtres.</td></tr>
<tr><td>Tous les 2 à 3 mois</td><td>Détartrage complet avec un produit adapté, puis rinçage.</td></tr>
<tr><td>Chaque année</td><td>Vérifier les joints, le filtre à eau si la machine en a un, et le goût de l'eau.</td></tr>
</tbody>
</table>

<h2>Ce qu'il faut demander avant d'acheter</h2>
<p>La question qui décide de la durée de vie d'une machine au Maroc n'est pas la marque, c'est la disponibilité des pièces. Avant de payer, demandez au vendeur : le groupe de brassage est-il disponible ? les joints ? le broyeur ? Et qui répare, au Maroc, sous garantie ? Une machine sans pièces détachées locales devient inutilisable à la première panne, même si elle était la meilleure de sa catégorie.</p>
<p></p>

<hr>
<p class="small">Fréquences indicatives, à adapter à la dureté de votre eau et à la notice du fabricant. Les liens renvoient vers les revendeurs cités ; aucune commission ne nous est versée aujourd'hui.</p>
""",
))

# ---------------------------------------------------------------- GUIDE 5
PAGES.append(dict(
    slug="acheter-machine-a-cafe-maroc.html",
    path="/guides/acheter-machine-a-cafe-maroc.html",
    kicker="Achat",
    title="Acheter une machine à café au Maroc : garantie, livraison, Amazon, douane",
    h1="Acheter une machine à café au Maroc : la liste à vérifier avant de payer",
    description="Garantie locale, livraison, achat sur Amazon depuis le Maroc, frais d'importation et pièces détachées : ce qu'il faut vérifier avant d'acheter une machine à café au Maroc.",
    date="22 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Acheter une machine à café au Maroc est simple ; acheter la bonne, au bon endroit, avec une garantie qui sert vraiment, l'est moins. Voici les points qui font la différence entre une bonne affaire et une machine qui finit au placard.</p>

<h2>1. La garantie : locale ou rien</h2>
<p>Les machines vendues par les enseignes marocaines affichent en général une garantie constructeur de deux ans, pièces et main-d'œuvre. Cette garantie a une valeur réelle parce qu'elle s'exerce au Maroc, chez un réparateur identifié.</p>
<p>Une machine achetée à l'étranger, même dans un circuit officiel, garde souvent une garantie limitée au pays d'achat. Autrement dit : en cas de panne, le retour se fait à vos frais, ou la réparation n'est pas prise en charge. Sur une machine à 5 000 DH, c'est le risque principal de l'achat transfrontalier.</p>

<h2>2. Acheter en ligne au Maroc</h2>
<ul>
  <li><strong>Délais.</strong> Comptez 24 à 72 heures pour les grandes villes, davantage pour les zones rurales.</li>
  <li><strong>Paiement.</strong> Le paiement à la livraison est courant et permet d'inspecter le colis. Ouvrez-le devant le livreur si l'enseigne le permet.</li>
  <li><strong>Retrait en magasin.</strong> Plusieurs enseignes proposent le retrait : c'est le moyen le plus sûr de vérifier la machine avant de l'emporter, et de refuser un modèle d'exposition.</li>
  <li><strong>Facture.</strong> Demandez une facture nominative : elle est indispensable pour faire jouer la garantie.</li>
</ul>

<h2>3. Acheter sur Amazon depuis le Maroc</h2>
<p>Cela peut valoir la peine pour un modèle introuvable localement, mais il faut regarder quatre choses avant de cliquer :</p>
<ol>
  <li><strong>La livraison internationale.</strong> Tous les articles ne sont pas expédiés vers le Maroc. Le prix affiché en France ne comprend pas la livraison internationale.</li>
  <li><strong>La tension et la prise.</strong> Le Maroc est en 220-240 V avec des prises de type C et E. Un modèle européen fonctionne ; un modèle américain en 110 V nécessite un transformateur, ce qui est déconseillé sur une machine chauffante.</li>
  <li><strong>La garantie.</strong> Elle sera généralement à faire valoir dans le pays d'achat, pas au Maroc.</li>
  <li><strong>Les frais à l'importation.</strong> Selon la valeur, le transporteur et le mode d'expédition, des droits et taxes peuvent s'appliquer à l'arrivée, et le montant est demandé avant la remise du colis. Demandez le total avant de payer, et prévoyez qu'un colis peut être retenu en douane plus longtemps que prévu.</li>
</ol>
<p>Notre règle : au-delà de 3 000 DH, l'écart de prix doit être important pour justifier la perte de la garantie locale. En dessous, la question se discute.</p>
<p><a class="cta" href="https://www.delonghi.ma/collections/machines-a-cafe" rel="noopener" target="_blank">Voir les prix chez De'Longhi Maroc</a></p>

<h2>4. Les pièces détachées, avant le prix</h2>
<p>Une machine à café vit dix ans si on trouve ses pièces. Demandez avant d'acheter : le groupe de brassage, les joints et le broyeur sont-ils disponibles au Maroc, et à quel prix ? Si le vendeur ne sait pas répondre, considérez que la réponse est non.</p>

<h2>5. La liste finale, en sept points</h2>
<table>
<caption>À vérifier dans cet ordre, avant de payer.</caption>
<thead><tr><th>Point</th><th>Ce qui doit être vrai</th></tr></thead>
<tbody>
<tr><td>Garantie</td><td>Deux ans, pièces et main-d'œuvre, exerçable au Maroc, écrite sur la facture.</td></tr>
<tr><td>Consommables</td><td>Capsules, filtres ou café en grains faciles à trouver près de chez vous.</td></tr>
<tr><td>Pièces</td><td>Groupe de brassage, joints et broyeur disponibles localement.</td></tr>
<tr><td>Prix comparé</td><td>Le prix du jour comparé chez au moins deux revendeurs, hors prix barré.</td></tr>
<tr><td>État</td><td>Machine neuve, pas un modèle d'exposition, emballage scellé.</td></tr>
<tr><td>Livraison</td><td>Frais et délai connus avant de commander ; colis ouvrable à la réception.</td></tr>
<tr><td>Facture</td><td>Nominative, avec le modèle exact et le numéro de série.</td></tr>
</tbody>
</table>

<h2>Et le budget du café ?</h2>
<p>La machine n'est qu'une partie de la dépense. Avant de choisir un modèle, faites le calcul du <a href="/guides/capsules-ou-grains-cout-par-tasse.html">coût par tasse</a> : sur trois ans, l'écart entre capsules et grains dépasse largement l'écart de prix entre les machines.</p>

<hr>
<p class="small">Page d'information, sans conseil juridique ni fiscal. Les règles d'importation dépendent de la valeur du colis et du transporteur : vérifiez le montant total avant de commander. Les liens renvoient vers les revendeurs cités ; aucune commission ne nous est versée aujourd'hui.</p>
""",
))
