# Génère le site statique Haydée dans ./site à partir des dossiers d'artistes.
# Usage : python3 build.py
import os, re, subprocess, shutil, unicodedata, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "src")
IMG = os.path.join(OUT, "images")

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

e = html.escape

# ---------------------------------------------------------------- données
# cat : céramique / objet / papier / sculpture / verre
ARTISTS = [
 dict(n=1, name="Yoan Béliard", cat="sculpture",
  bio="""Diplômé en arts appliqués d’Olivier de Serres et de l’École Boulle, Yoan Béliard vit et travaille à Poitiers. De ce parcours, il garde un goût pour la transversalité entre les disciplines. Son travail est ainsi nourri de références archéologiques, techniques, des sciences de la terre et de littérature d’anticipation. Les réalisations en plâtre de ces dernières années s’attachent, par des manipulations d’images et de moulages, à créer des dialogues entre ces éléments associés qui donnent accès à de nouvelles temporalités et narrations.
Son travail est présent dans plusieurs collections en France et à l’étranger, notamment au Frac PACA et Grand Large. Il est représenté par la galerie Valérie Delaunay à Paris.""",
  works=["« Lieu-dit »", "« Le pacte »"],
  details="Plâtre, fibre, pigment, toner et acier — 29 × 21 × 3,5 cm — 2022. Signée et numérotée. Édition de 8 + 2 épreuves d’artiste, chacune de couleur unique."),
 dict(n=2, name="Fabien Boitard", cat="papier",
  bio="""Diplômé des Beaux-Arts de Bourges, Fabien Boitard vit et travaille à Aniane. Il développe une peinture figurative basée sur la polyfacture : flou, net, couleur, non-couleur, le jeté, le posé, l’effacé… Chaque facture induit une gestuelle spécifique, une forme pure relevant d’un choix identifiable — affirmant sa volonté de garantir un subjectivisme total.
Soutenu par la DRAC, exposé et collectionné par le FRAC Occitanie, il a participé à de nombreuses résidences (Marseille, New York, Roumanie…) et à la biennale Territoire #SOL en 2021 au MO.CO de Montpellier. Il a co-fondé en 2003 l’association « LA CIT », destinée à montrer l’art contemporain en milieu rural. Il est représenté par la Galerie Benjamin Derouillon à Paris.""",
  works=["« Le chien »", "« Vue de l’atelier »", "« Pendant »"],
  details="Impression pigmentaire sur papier Etching Cotton Rag 315 g, qualité musée — 50 × 60 cm — 2022. Numérotées et signées. Édition de 15 + 2 épreuves d’artiste."),
 dict(n=3, name="Olaf Breuning", cat="céramique",
  bio="""Né en 1970 en Suisse, Olaf Breuning vit et travaille à New York. Se considérant comme « un artiste naïf, un enfant des temps postmodernes », il associe sa pratique à une forme de légèreté, d’humour et de désinvolture. Quel que soit le médium — dessin, sculpture, photographie, film ou installation — il cherche à s’approprier et transfigurer des icônes culturelles préexistantes, mélangeant le sérieux, le caricatural et l’étrange.
Son œuvre brouille les limites entre réalité et fiction. Ses travaux sont présentés dans de nombreuses expositions internationales et intègrent des fonds d’art public, comme celui de la Ville de New York, qui a présenté l’une de ses installations à Central Park en 2014.""",
  works=["« Mr Buttermutter »", "« Mrs Superhappy »", "« Mr Alotofpressure »", "« Mrs Morningeyes »", "« Mr Saladforlunchalwaysgood »"],
  details="Carreau de faïence, sublimation — 10,7 × 10,7 cm — 2023. Édition de 50."),
 dict(n=4, name="Clémentine Fort", cat="objet",
  bio="""Clémentine Fort est artiste associée du Bel Ordinaire et membre fondatrice du collectif Maison des Éditions. Elle développe depuis 2005 un travail qui met en jeu la sculpture, la photographie et l’écriture, diffusé à la Villa Empain à Bruxelles, au musée de la céramique de Samadet, lors du Parcours des collectionneurs à Paris ou encore à ActOral à Marseille.
Sa recherche interroge la notion de décoratif au sens large : celle qui embrasse l’architecture, la décoration intérieure mais aussi l’histoire de l’art. Ses travaux récents recomposent les vocabulaires graphiques des modes de circulation, en trois mouvements : Bordeaux (Continuum), Pau (Bel Ordinaire), Bayonne (Station V).""",
  works=["« Tablouret » petit modèle", "« Tablouret » grand modèle", "« Mobile » petit modèle"],
  details="Série « Le cheval sous le tapis ». Tables en chêne et listels en céramique (25 × 32 × 20 cm / 45 × 25 × 20 cm). Mobile en bois et métal peint, L. 90 cm."),
 dict(n=5, name="Armand Jalut", cat="papier",
  bio="""Armand Jalut vit et travaille à Paris. Sa peinture évoque une iconographie qui cultive l’ambiguïté et les paradoxes. Il extrait des fragments de ses collections d’images, les soumet à des mouvements, des jeux combinatoires, et conçoit un dispositif pictural ambivalent. Devenus artefacts, ces objets hyper-figurés s’enrichissent d’un potentiel narratif aux réminiscences fantastiques et érotiques.
Il a exposé au Musée d’Art Moderne de la Ville de Paris, au Palais de Tokyo, au CNEAI, aux Abattoirs – FRAC Midi-Pyrénées… Ses œuvres font partie des collections du MAM Paris, de la Fondation Colas, du Musée de l’Abbaye Sainte-Croix et du FMAC. Il est représenté par la galerie Michel Rein.""",
  works=["« Turn It Up »", "« Loose Fit »"],
  details="Impression pigmentaire sur papier Etching Cotton Rag 315 g, qualité musée — 50 × 65 cm — 2022. Numérotée et signée. Édition de 15 + 2 épreuves d’artiste."),
 dict(n=6, name="Lamarche-Ovize", cat="céramique",
  bio="""Florentine et Alexandre Lamarche-Ovize (1978 et 1980) travaillent ensemble depuis 2006 et vivent à Bobigny. Leur pratique combine dessins et céramiques et met en jeu les styles et modes de représentation hérités de l’histoire de l’art et de l’artisanat — un langage visuel soutenu par le dessin, pour le dessin.
Leur travail a fait l’objet de nombreuses expositions personnelles (MASC Les Sables-d’Olonne, Le 19 CRAC, Musée des beaux-arts de La Chaux-de-Fonds, Frac Normandie, Galerie G-N Vallois…) et de résidences au Drawing Center de New York et à Guadalajara. Leurs œuvres sont dans les collections du CNAP, de la Cité de la céramique à Sèvres et de plusieurs Frac.""",
  works=["« Mégot »"],
  details="Céramique émaillée — 9 × 5 cm — 2022."),
 dict(n=7, name="Silje Lindrup", cat="verre",
  bio="""Silje Lindrup vit et travaille au Danemark. Entourée d’artistes, elle commence dès l’adolescence à souffler le verre. Diplômée de l’École nationale du verre de Pukeberg et de Konstfack à Stockholm, elle crée, avec le verre comme matériau premier, des objets à la frontière entre l’art et l’artisanat.
Intéressée par les processus vivants où le corps, la technique et la matière décident ensemble du résultat, elle s’efforce de repousser les limites de la fabrication traditionnelle du verre. L’énergie, le mouvement et le hasard sont les mots-clés de sa pratique.""",
  works=["« Tursus »"],
  details="Vase en verre soufflé — 19 × 19 × 9 cm — 2022. Pièce unique."),
 dict(n=8, name="Vincent Loiret", cat="objet",
  bio="""Vincent Loiret vit et travaille à Pantin. Diplômé de l’École Boulle et de l’École Normale Supérieure de Cachan, ses premiers travaux sont traversés par le dysfonctionnel, l’inconfort et l’étrangeté, jamais loin du design radical. Le projet Les Assistants Domestiques — un ensemble d’objets dangereux interrogeant la fonction réelle des objets — est présenté pour la première fois à la Villa Noailles en 2010.
Ses productions récentes sont de plus en plus sculpturales et jouent avec l’équilibre et les matières. Il est représenté par la Tools Galerie à Paris.""",
  works=["Bougeoirs PM, MM, GM", "« Marie-Antoinette »", "« TOLO », lampe"],
  details="Bougeoirs en résine et laiton, 2022–2024. Lampe en résine, bois, acier et laiton, 2026. Chaque pièce est unique et fabriquée par l’artiste."),
 dict(n=9, name="Aurélie Mathigot", cat="objet",
  bio="""Formée en histoire de l’art et en philosophie à la Sorbonne, diplômée des Beaux-Arts d’Aix-en-Provence, Aurélie Mathigot vit et travaille à Paris. Plasticienne, elle a remis au goût du jour un art historique : celui de la broderie et du crochet. En 2012, elle reçoit le Grand Prix de la création de la Ville de Paris, catégorie métiers d’art.
Sa démarche n’est pas que ludique : elle questionne les notions de surabondance et du temps qui nous échappe, à travers des techniques artisanales issues du quotidien, qui nécessitent beaucoup de temps dans leur exécution.""",
  works=["« Flow »"],
  details="Multiprise dont le fil électrique a été crocheté (coton bleu outremer, écru et marron clair) — L. 124 cm — 2020–2022. Œuvre originale."),
 dict(n=10, name="Théodore Melchior", cat="objet",
  bio="""Diplômé en expression plastique de l’ESAD de Reims, Théodore Melchior vit et travaille à Paris. Il s’applique à construire les vestiges surréalistes d’une société grotesque et grandiose, contente de soi mais perdue d’avance. Il explore pour cela de nombreux supports : installation, sculpture, mise en scène, vidéo, écriture, édition, podcast. Sa quête plastique et narrative poursuit, dans un même élan d’humour et de romantisme, les turpitudes du monde moderne, entre splendeur passée et catastrophes annoncées.
Exposition personnelle « Le Petit Déjeuner is the Most Important Meal of the Day » au Floréal Belleville (2019), exposition collective Miniatures au Confort Mental (2021). Il fait partie du collectif Chevaline Corporation.""",
  works=["Téléphones"],
  details=""),
 dict(n=11, name="Linda Merad", cat="papier",
  bio="""Diplômée en design en 2014, Linda Merad est une illustratrice française qui vit et travaille à Paris. À travers une pratique du dessin au crayon, elle juxtapose des univers distincts pour créer des décalages qui privilégient une forme d’humour ou d’onirisme. Ses inspirations mêlent images glanées sur Internet, jeux de mots et références à la culture populaire.
La vie quotidienne est une source d’inspiration infinie qu’elle transforme en une imagerie curieuse et onirique. Ses œuvres, souvent narratives, sont proches d’une figuration abstraite et suggérée. Elle a récemment signé une collaboration avec Hermès.""",
  works=["« Shoe Flirt »", "« Fungimorphosis »", "« Belly Man »"],
  details="Impression pigmentaire sur papier Etching Cotton Rag 315 g, qualité musée — format A4 — 2022. Numérotée et signée. Édition de 25 + 2 épreuves d’artiste."),
 dict(n=12, name="Mimimotto", cat="céramique",
  bio="""Suzie Cuvelier est photographe, réalisatrice et céramiste, basée à Paris. Diplômée des Beaux-Arts de Paris et formée à la photographie aux Gobelins, elle développe depuis plus de dix ans une pratique à la croisée de l’art visuel, de la mode et de l’artisanat. Son travail a été présenté au Foam Museum d’Amsterdam et au Palais Galliera à Paris.
En 2023, elle fonde son atelier à Alfortville et crée Mimimotto. Elle façonne des contours irréguliers, des anses sculptées comme des excroissances, des bords plissés et ondulés qui rappellent coraux, pétales ou coquillages — comme si l’objet continuait de croître après sa création. Une céramique expressive, qui assume l’imparfait.""",
  works=["« Passion Anse 1 »", "« Passion Anse 2 »"],
  details="Tasses en porcelaine émaillée — 2025. Pièces uniques."),
 dict(n=13, name="Of Ceramica", cat="céramique",
  bio="""Of Ceramica est fondé par une artiste multidisciplinaire née à Paris en 1979, diplômée des Arts Décoratifs de Strasbourg (section Objet) puis en photographie aux Arts Décoratifs de Paris. Son univers est ludique et décalé. Elle tourne aussi bien qu’elle modèle la terre, en fonction de ses projets.
Of Ceramica commence à créer des nez en utilisant les chutes de terre de ses autres créations en grès ; ils font désormais partie à part entière de son travail. Of Ceramica existe depuis 2018.""",
  works=["« Chemise »", "« Bob »", "« Nez »", "« Lucky »", "« Mud »"],
  details="Grès émaillé ou grès noir brut. Œuvres uniques, faites main."),
 dict(n=14, name="Studio Reiser", cat="verre",
  bio="""Diplômée de Beckmans College of Design en 2018, Lisa Reiser vit et travaille à Sundsvall, en Suède. L’instinct et l’onirisme la guident à travers sa pratique. Son travail de sculpture est principalement en verre soufflé, mais elle pratique aussi la céramique et les objets en métal. Elle a participé à de nombreuses expositions et foires en Suède et à Milan.""",
  works=["« Tassvas »"],
  details="Vase en verre — 27 × 19 × 8 cm — 2022. Œuvre originale."),
 dict(n=15, name="Jeanne Tresvaux du Fraval", cat="papier",
  bio="""Diplômée de l’École des Arts Décoratifs de Paris en 2020, Jeanne Tresvaux du Fraval a également étudié à la Rietveld Academie d’Amsterdam et aux Beaux-Arts de Paris-Cergy. Plasticienne et designer, sa pratique explore les phénomènes communs et tente de les révéler pour leur accorder une attention nouvelle.
Puisant dans les archives des catalogues d’objets industriels, elle déconstruit les objets à travers le dessin, la céramique, le vêtement et l’installation : la trame se substitue à l’utile, le papier remplace la porcelaine. Toutes ses pièces sont munies d’un système d’accroche — œillet, anse, corde — de sorte à être archivées. Finaliste de la Design Parade de la Villa Noailles.""",
  works=["« Robe »", "« Chemise »", "« Chapeau »"],
  details="Carton de bois blanc découpé et sérigraphié — Chemise 65 × 35 cm / Robe 98 × 52 cm / Chapeau 43 × 20 cm — 2020. Édition en 2 exemplaires."),
]

ABOUT = """Haydée est née d’une passion commune pour l’art. Une galerie et maison d’édition, pour vous accompagner dans la constitution de votre collection personnelle, pour partager une sélection unique d’œuvres qui nous touchent, d’objets qui ont du sens. Avec un goût revendiqué pour l’éclectisme et les univers singuliers.
Haydée, en référence à l’héroïne du film d’Éric Rohmer « La Collectionneuse ». Celle-ci ne collectionne pourtant pas les œuvres d’art, mais les hommes, en toute liberté, avec pour moteur un désir peut-être dans une quête d’esthète. C’est cette liberté, ce désir de beauté que nous défendons : une curiosité, une manière de s’affranchir des habitudes, de voir les choses différemment, d’oser des œuvres différentes, et de s’entourer de belles choses au gré des rencontres.
La collection est une quête perpétuelle d’œuvres originales, une quête où l’argent ne doit pas forcément jouer un rôle central. Il s’agit avec Haydée de découvrir des artistes émergents ou confirmés au travers d’éditions limitées. C’est le cœur qui doit guider le choix des œuvres.
Des artistes internationaux ont réalisé des éditions exclusives pour Haydée : une sélection riche et hétéroclite — céramique, verre soufflé, plâtre, couleurs, impressions — à l’image de nos coups de cœur. Nous souhaitons qu’elle vous touche comme ces œuvres nous ont touchées.
Haydée est une invitation à la collection. Une collection qui vous ressemble."""

CATS = ["céramique", "objet", "papier", "sculpture", "verre"]

# ---------------------------------------------------------------- images
SKIP_EXT = (".pdf", ".pages", ".afpub", ".ds_store")

def resize(src, dst, size):
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82",
                    "-Z", str(size), src, "--out", dst], check=True, capture_output=True)

def collect(a):
    folder = next(d for d in os.listdir(ROOT) if re.match(rf"^{a['n']}\)", d))
    path = os.path.join(ROOT, folder)
    files = sorted(f for f in os.listdir(path) if not f.lower().endswith(SKIP_EXT) and not f.startswith("."))
    portrait, works, videos = None, [], []
    for f in files:
        if f.lower().endswith(".mp4"):
            videos.append(f); continue
        # portrait = « N) NOM-AVEC-TIRETS.jpg »
        if portrait is None and re.match(rf"^{a['n']}\) [^ ]+(-[^ ]+)*\s?\.jpe?g$", f, re.I) and "-" in f:
            portrait = f; continue
        works.append(f)
    # captures d'écran en dernier, photos HD d'abord
    works.sort(key=lambda f: (f.startswith("Capture"), f))
    s = slug(a["name"])
    os.makedirs(os.path.join(IMG, s), exist_ok=True)
    out = dict(portrait=None, works=[], videos=[])
    if portrait:
        resize(os.path.join(path, portrait), os.path.join(IMG, s, "portrait.jpg"), 1200)
        out["portrait"] = f"/images/{s}/portrait.jpg"
    for i, f in enumerate(works, 1):
        resize(os.path.join(path, f), os.path.join(IMG, s, f"{i:02d}.jpg"), 1600)
        out["works"].append(f"/images/{s}/{i:02d}.jpg")
    for i, f in enumerate(videos, 1):
        dst = os.path.join(IMG, s, f"v{i}.mp4")
        if not os.path.exists(dst): shutil.copy(os.path.join(path, f), dst)
        out["videos"].append(f"/images/{s}/v{i}.mp4")
    return out

# ---------------------------------------------------------------- export Markdown (une fois)
def q(x): return '"' + x.replace('\\','\\\\').replace('"','\\"') + '"'

def main():
    for a in ARTISTS:
        s = slug(a["name"]); d = collect(a)
        L = ["---", f"nom: {q(a['name'])}", f"ordre: {a['n']}", f"categorie: {a['cat']}",
             f"portrait: {d['portrait'] or ''}", "oeuvres:"] + [f"  - {q(w)}" for w in a["works"]] + \
            [f"details: {q(a['details'])}", "images:"] + [f"  - {w}" for w in d["works"]] + \
            (["videos:"] + [f"  - {v}" for v in d["videos"]] if d["videos"] else ["videos: []"]) + ["---", "", a["bio"].strip().replace("\n", "\n\n"), ""]
        open(os.path.join(OUT, "artistes", f"{s}.md"), "w").write("\n".join(L))
    open(os.path.join(OUT, "la-collectionneuse.md"), "w").write(
        "---\ntitre: La Collectionneuse\nsignature: Elissa Castelbou\nlayout: about.njk\npermalink: /la-collectionneuse/\n---\n\n" + ABOUT.strip().replace("\n", "\n\n") + "\n")
    print("ok")

if __name__ == "__main__":
    main()
