# Analyse initiale — IA B

Fournisseur : google · modèle : gemini-4-hydrogen · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : 11bdd1612765b17772aec0df85d9f4be6ac7dd9444391d0439a208d74e76b404
Coût : 0.2524 $ (33703 jetons lus, 26916 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

Le contre-audit du classement des 124 agences d'Antibes (relevé du 29/11/2026, méthode v6) confirme l'exactitude arithmétique du recalcul déterministe (124/124 notes et rangs conformes), la traçabilité du tirage aléatoire (drand round 34433812) et la conformité des 20 dates de création d'entreprises vérifiables dans le registre officiel, tandis que l'éditeur (SARL GESTION CASSINI) n'exploite aucune agence dans ce classement local. En revanche, l'audit met en évidence des vulnérabilités méthodologiques et documentaires majeures : 65,3 % des avis comptés (3 930 sur 6 018) n'ont pas de profil de transaction précisé (leur exclusion déplacerait 120 agences sur 124, jusqu'à 72 rangs), les arrondis intermédiaires et finaux contredisent le texte public sur le rang selon la note exacte (affectant 100 notes et 6 rangs), et la méthode favorise nettement les réseaux (+11,43 pts) et les agences à fort volume d'avis (+22,44 pts sur les petits volumes) via les critères web formels. Enfin, les données primaires, les textes d'avis et le dédoublonnage ne sont pas vérifiables dans les exports, 11 vérifications SIREN sur 35 ont échoué techniquement, et 1 cas d'honoraires relu (lmi-la-mission-immobiliere) présente une anomalie de notation par rapport à la page /location.

## Constats

### B-1 · Dépendance massive du classement aux 3 930 avis sans profil précisé (65,3 % des avis comptés)

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Près de deux tiers des avis retenus pour calculer les piliers Avis et Service n'ont aucun profil d'auteur explicite et sont tous inclus par défaut. Le test contrefactuel montre qu'exclure ces avis bouleverse 96,8 % du classement (120 rangs modifiés sur 124, déplacement médian de 9,5 places et maximal de 72 places), même si le top 10 reste relativement stable (9 agences sur 10 inchangées).

Preuves : tests_biais.avis_non_precises.avis_non_precises = 3930 ; tests_biais.avis_non_precises.dont_comptes = 3930 ; tests_biais.avis_non_precises.avis_comptes = 6018 ; tests_biais.avis_non_precises.part_dans_les_avis_comptes = 0.653 ; tests_biais.avis_non_precises.exclus_faute_de_profil = 0 ; tests_biais.avis_non_precises.scenario_sans_non_precises : rangs_changes = 120, deplacement_max = 72, deplacement_median = 9.5, top10_inchanges = 9

Incertitude : Les textes et plateformes d'origine des 3 930 avis non précisés ne figurent pas dans le paquet ; il est donc impossible de mesurer quelle proportion correspond effectivement à de la location, de la gestion ou du syndic plutôt qu'à de la vente.

### B-2 · Avantage structurel marqué pour les réseaux (+11,43 pts) et les grands volumes d'avis (+22,44 pts)

Catégorie : biais · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Les agences sous enseigne de réseau dominent nettement les indépendantes (+11,43 pts), principalement grâce à un écart de +31,8 pts sur le pilier Honoraires (85,7 contre 53,9) et de +15,8 pts sur Information (69,7 contre 53,9), la conformité formelle des sites étant notée mais non le niveau des tarifs. Parallèlement, le tiers supérieur en volume d'avis surclasse le tiers inférieur de +22,44 pts sur la note globale et sur l'ensemble des six piliers. Par déduction arithmétique sur les effectifs (124 - 30 - 72 = 22), les 22 agences dont la date de création est absente (V-10d) obtiennent une moyenne globale implicite d'environ 51,06/100 (avec environ 6,7 en Confidentialité et 28,6 en Honoraires), illustrant la forte pénalisation des structures sans site ou sans mentions légales complètes.

Preuves : tests_biais.groups.reseau (n=20) : note_moyenne = 72.79, hono = 85.7, info = 69.7, avis = 74.7 ; tests_biais.groups.independante (n=104) : note_moyenne = 61.36, hono = 53.9, info = 53.9, avis = 67.2 ; tests_biais.groups.grand_volume_avis (n=42) : note_moyenne = 75.09, avis = 81.9, serv = 76.2, hono = 72.8 ; tests_biais.groups.petit_volume_avis (n=41) : note_moyenne = 52.65, avis = 56.1, serv = 53.4, hono = 50.2 ; tests_biais.groups.toutes (n=124) : note_moyenne = 63.2 vs societe_moins_10_ans (n=30) = 66.27 et societe_10_ans_et_plus (n=72) = 65.63

Incertitude : Les groupes étant corrélés entre eux (ex. réseaux souvent dotés de sites standardisés et de volumes plus élevés), les statistiques descriptives de groupes ne permettent pas d'isoler la part purement causale de chaque facteur sans les scores individuels des 124 agences.

### B-3 · Contradiction entre le texte public et le code sur les arrondis (I-7) : 100 notes et 6 rangs modifiés

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

La documentation publique (section 9) affirme que les agences sont classées selon leur note exacte sans arrondi de rang, alors que l'implémentation de l'éditeur arrondit au dixième chaque sous-critère et pilier puis au centième la note servant au classement. À Antibes, cet écart modifie 80,6 % des notes publiées (100 sur 124) et déplace 6 agences d'un rang.

Preuves : regles_appliquees_absentes_ou_contraires_au_texte[I-7] : kind = contradiction, text_quote = 'Les agences sont rangées selon leur note exacte.' ; regles_appliquees_absentes_ou_contraires_au_texte[I-7] : rule = 'Chaque sous-critère et chaque pilier sont arrondis au dixième ; la note est calculée à partir des piliers arrondis, puis arrondie au centième.' ; effet_des_regles_vs_texte_initial.I-7 : notes_changees = 100, rangs_changes = 6, deplacement_median = 1.0, deplacement_max = 1, top10_inchanges = 10

Incertitude : Aucune donnée sur l'identité des 6 agences dont le rang varie d'une place à Antibes.

### B-4 · Opacité sur les données primaires, les textes d'avis et le dédoublonnage (non vérifiables dans les exports)

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Bien que les formules d'agrégation soient reproductibles à partir des exports, l'audit déterministe indique explicitement que les données primaires et le dédoublonnage restent non vérifiés. L'absence des textes d'avis dans les exports publics empêche de contrôler de manière indépendante la détection des doublons (V-6), le partage d'avis (V-7) et le périmètre des avis retenus.

Preuves : resultats_deterministes.statuts.donnees_primaires = non_verifiees ; resultats_deterministes.statuts.dedoublonnage = non_verifie ; controles[V-6] : 'avis déclarés doublons par le site (non vérifiable à partir des exports : les textes ne sont pas publiés)' ; controles[V-7] : 'le partage est détecté sur le texte, que l’export ne contient pas'

Incertitude : Sans accès aux textes complets des avis et aux captures brutes hors échantillon tiré au sort, un auditeur externe ne peut ni confirmer l'absence réelle de doublons (0 déclaré en V-6) ni vérifier le filtrage des avis Google ou l'exactitude des problèmes signalés lus par l'IA.

### B-5 · Forte instabilité des rangs intermédiaires selon les pondérations et l'ancienneté (jusqu'à 111 rangs modifiés)

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Même si l'ancienneté ne pèse que 3,8 % de la note totale, sa suppression modifie 111 classements sur 124 (89,5 %, jusqu'à 8 rangs). Une variation de +/- 20 % du poids des principaux piliers (Avis, Service, Honoraires, Confidentialité) entraîne entre 72 et 93 changements de rang (jusqu'à 14 places pour -20 % sur Avis). À l'inverse, le haut du classement reste robuste : 9 ou 10 agences du top 10 demeurent inchangées dans l'ensemble des 13 scénarios.

Preuves : tests_biais.scenarios.sans_anciennete : rangs_changes = 111, deplacement_max = 8, deplacement_median = 2, top10_inchanges = 9 ; tests_biais.scenarios.hono_moins20 : rangs_changes = 93, deplacement_max = 10, deplacement_median = 2.0 ; tests_biais.scenarios.serv_moins20 : rangs_changes = 92, deplacement_max = 6, deplacement_median = 2.0 ; tests_biais.scenarios.avis_moins20 : rangs_changes = 85, deplacement_max = 14, deplacement_median = 2 ; tests_biais.scenarios.avis_plus20 : rangs_changes = 84, deplacement_max = 10, deplacement_median = 2.0 ; tests_biais.scenarios.hono_plus20 : rangs_changes = 82, deplacement_max = 12, deplacement_median = 2.0

Incertitude : La forte sensibilité de rang dans le ventre du classement reflète vraisemblablement un resserrement des notes globales autour de la moyenne (63,2), mais la distribution complète des 124 notes n'est pas fournie.

### B-6 · Limites du critère d'ancienneté : 22 agences à valeur neutre 50, 0 date d'enseigne relevée et 15/35 fiches registre non vérifiées

Catégorie : anciennete · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

D'une part, 22 agences sur 124 (17,7 %) n'ont pas de date de création relevée et reçoivent la note neutre 50, supérieure à la moyenne des sociétés de moins de 10 ans (29,3), ce qui crée une incohérence favorable par défaut d'information. D'autre part, le classement assimile l'ancienneté commerciale à la date de création de la personne morale (SIREN) sans aucune date d'enseigne relevée (0/124 en V-10b) : 7 sociétés exploitant 15 agences différentes (V-10) transmettent ainsi leur ancienneté historique à toutes leurs enseignes ou succursales, empêchant de distinguer une nouvelle enseigne adossée à une société ancienne.

Preuves : controles[V-10d] : count = 22 (valeur neutre 50) ; controles[V-10b] : count = 0 sur 124 (date de lancement d'enseigne non relevée) ; controles[V-10] : count = 7 groupes SIREN regroupant 15 agences ; registre_entreprises.counts : conforme = 20, registre_injoignable = 11, siren_non_publie = 4 ; tests_biais.groups.societe_moins_10_ans : anc = 29.3

Incertitude : Les 11 échecs HTTPError sur l'API recherche-entreprises.api.gouv.fr empêchent de confirmer la date exacte de 11 sociétés de l'échantillon (dont 5 appartenant à des groupes multi-agences).

### B-7 · Anomalie de notation du barème de lmi-la-mission-immobiliere (0 partout malgré un barème location TTC et payeur sur la page relevée)

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

La page relevée (/location) contient effectivement des honoraires chiffrés en TTC avec indication claire du payeur (propriétaire / locataire) pour la location et la gestion, ce qui contredit une note de 0/67, 0/30 et 0/48 si les honoraires affichés étaient pris en compte. À tout le moins, l'outil a indexé la page Location au lieu de vérifier la section Transaction ou une page dédiée aux honoraires de vente.

Preuves : baremes_relus[lmi-la-mission-immobiliere].points_publies : Barème publié 0/67, Montants TTC 0/30, Payeur indiqué 0/48, Barème complet 0/34 ; baremes_relus[lmi-la-mission-immobiliere].url = https://www.lamission-immo.fr/location ; baremes_relus[lmi-la-mission-immobiliere].texte_page : 'Offre Sérénité: 10% TTC... HONORAIRES PROPRIETAIRE... HONORAIRES LOCATAIRE...' ; baremes_relus[lmi-la-mission-immobiliere].texte_page : menu comportant un onglet 'Transaction'

Incertitude : Il reste impossible à juger sur ce seul texte si l'onglet Transaction du site contient un barème de vente ; si la notation porte exclusivement sur les honoraires de vente, l'absence de barème de vente sur /location expliquerait le 0, mais le relevé a ciblé la mauvaise URL.

### B-8 · Impossibilité de vérifier les critères d'honoraires pour 6 agences relues (échecs de lecture) et réserve sur 3 pages d'accueil

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Sur les 20 agences tirées au sort dans baremes_relus, 6 cas sont impossibles à juger sur le texte fourni (2 PDF sans texte extractible notés 131/179, 2 erreurs HTTP notées 0, 1 page vide de tarifs et 1 page renvoyant à un document téléchargeable notées 20/100 valeur fixe). Pour 3 autres agences (cote-d-azur-immobilier-services, huinspect, milan-cip), la page d'accueil ne montre ni barème ni lien Honoraires (ce qui est cohérent avec 0 point), sans qu'on puisse exclure la présence d'un barème dans leurs Mentions légales.

Preuves : baremes_relus[agence-garoupe-cap-d-antibes] : status = 'contenu_insuffisant (page dynamique ?)', points = 67/30/0/34 ; baremes_relus[brun-immobilier-antibes-juan-les-pins] : status = 'contenu_insuffisant (page dynamique ?)', points = 67/30/0/34 ; baremes_relus[argent-group-immo] et [avis-immobilier-juan-les-pins] : status = echec, error = HTTPError, points = 0/0/0/0 ; baremes_relus[agence-central-office] : points = 20/100 (valeur fixe), texte_page sans grille tarifaire ; baremes_relus[center-bay-immobilier] : points = 20/100 (valeur fixe), texte_page = 'available in a downloadable document' ; baremes_relus[cote-d-azur-immobilier-services], [huinspect], [milan-cip] : page = site, points = 0/0/0/0, lien 'Mentions légales' présent mais non relu

Incertitude : Pour agence-garoupe-cap-d-antibes et brun-immobilier (PDF probablement scannés en image) et center-bay-immobilier (document téléchargeable via bouton), le contenu réel n'est pas extractible dans le paquet ; pour les 3 pages d'accueil notées 0, un barème pourrait figurer dans leurs Mentions légales non collectées.

### B-9 · Écarts et omissions de documentation entre la méthode publiée et le code (I-1, I-2, I-4, I-6, I-8, I-10, I-11, I-13)

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

Outre la règle d'arrondi (I-7), le code comporte une contradiction sur les doublons dans la régularité (I-4), deux ambiguïtés (I-6 et I-11) et cinq règles absentes du texte public : pondération fixe 0,5 des plateformes agrégées (I-1), calcul de la moyenne de Nice sur toutes les agences listées dans agregats-plateformes.csv (I-2), périmètre des réponses aux avis négatifs (I-8), traitement des dates partielles d'ancienneté (I-10) et algorithme de reconnaissance des doublons/avis partagés (I-13). À Antibes, I-4, I-6 et I-11 restent toutefois sans effet pratique sur les notes et classements.

Preuves : regles_appliquees_absentes_ou_contraires_au_texte[I-4] : contradiction (dénominateur de régularité compte les doublons) ; regles_appliquees_absentes_ou_contraires_au_texte[I-6] : ambiguïté (redistribution des 15 % de régularité malgré l'absence de redistribution d'un pilier) ; regles_appliquees_absentes_ou_contraires_au_texte[I-11] : ambiguïté (départage tous profils confondus puis ordre interne) ; regles_appliquees_absentes_ou_contraires_au_texte[I-1, I-2, I-8, I-10, I-13] : non_documente ; effet_des_regles_vs_texte_initial : I-4 (0 rang), I-6 (0 rang), I-11 (0 rang)

Incertitude : Si I-4, I-6 et I-11 n'ont aucun impact mesuré sur les notes et rangs d'Antibes dans cet instantané, l'impact de règles non documentées comme les seuils de dédoublonnage (I-13) ou le poids fixe de 0,5 sur les plateformes non relevées avis par avis (I-1) n'est pas chiffré.

### B-10 · Conflit d'intérêts direct écarté à Antibes, mais persistance du pilotage méthodologique par un concurrent niçois et lissage vers la moyenne de Nice

Catégorie : conflit_interets · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

SARL GESTION CASSINI n'étant pas classée à Antibes, aucun biais d'auto-favoritisme direct ni de traitement préférentiel local n'est observé (0 occurrence éditeur dans V-6, V-13, V-15e et anciennete_depuis_enseigne). Néanmoins, la méthode reste conçue par un acteur concurrent sur le marché azuréen, et les notes d'avis d'Antibes sont lissées vers la moyenne simple de Nice (4,47) plutôt que vers la référence propre du marché antibois.

Preuves : classement.editeur = SARL GESTION CASSINI, agences_editeur = ['gestion-cassini', 'immovendu'] ; tests_biais.groups.editeur.n = 0, agences_editeur = {} ; resultats_deterministes.recalcul.m_ref = 4.47 ; regles_appliquees_absentes_ou_contraires_au_texte[I-2] : moyenne simple de Nice (4,453 au 15/11/2026)

Incertitude : L'effet comparatif du lissage bayésien vers la moyenne de Nice (4,47) par rapport à un lissage vers la moyenne locale d'Antibes n'est pas chiffré dans le paquet.

### B-11 · Incohérence sur 14 avis partagés entre k agences dans les exports (contrôle V-7)

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Le contrôle V-7 relève 14 avis déclarés comme partagés entre k agences mais apparaissant sur un autre nombre de fiches dans l'export, sur des paires d'agences appartenant au même groupe ou réseau (Century 21, Orpi Pitois, et le duo Sequoia / Anne Leblond sous le même SIREN 477507172). Faute de publication des textes des avis dans l'export, la cause exacte (périmètre multi-villes ou erreur de drapeau) ne peut être tranchée.

Preuves : controles[V-7] : severity = mineur, count = 14 ; controles[V-7].agencies : 6 agences (2 Century 21, 2 Orpi Pitois, Anne Leblond, Sequoia Immobilier)

Incertitude : L'impact exact de ces 14 avis sur les notes des 6 agences concernées n'est pas calculable sans les textes et la table brute des avis.

### B-12 · Hétérogénéité du périmètre des « agences immobilières » classées (présence d'acteurs d'expertise/tourisme et promoteur/neuf)

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

La relecture des sites montre au moins deux profils atypiques dans le classement : huinspect se positionne principalement comme cabinet d'évaluation et organisme agréé de classement des meublés de tourisme (bien qu'évoquant aussi achat/vente/location), tandis que milan-cip se présente comme spécialiste de programmes neufs et gestion de patrimoine. Comparer ces acteurs sur les mêmes critères qu'une agence de transaction classique (notamment l'affichage d'un barème de transaction) peut fausser leur évaluation.

Preuves : baremes_relus[huinspect].texte_page : 'HUINSPECT: Experts immobiliers Antibes... Organisme Agréé Atout France... classement officiel des meublés de tourisme... Expert en évaluation immobilière' ; baremes_relus[milan-cip].texte_page : 'L'immobilier neuf sur la Côte d'Azur Un portefeuille de 108 programmes neufs... Conseil en gestion de patrimoine & immobilier neuf'

Incertitude : L'activité réelle d'intermédiation immobilière (carte T et mandats classiques) de ces sociétés n'est pas directement mesurable au-delà du texte de leur page d'accueil ; cet examen ne porte que sur les 20 agences de baremes_relus.

### B-13 · Forte corrélation (+12,45 pts) entre la présence d'un outil d'estimation en ligne (pourtant non noté) et les piliers web

Catégorie : biais · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Bien que le critère d'estimation en ligne soit exclu du calcul en méthode v6, les 88 agences qui en disposent obtiennent 12,45 points de plus que les 36 qui en sont dépourvues, avec des écarts considérables en Honoraires (+33,3 pts) et en Information (+23,4 pts). Cela confirme que les piliers documentaires du classement récompensent fortement la maturité digitale des agences.

Preuves : classement.methode.version : 'estimation en ligne non notés' ; tests_biais.groups_definition.outils_numeriques : 'critère Estimation en ligne du prix de vente (non applicable : exclu)' ; tests_biais.groups.estimation_en_ligne (n=88) : note_moyenne = 66.82, hono = 68.7, info = 63.3, conf = 47.6 ; tests_biais.groups.sans_estimation_en_ligne (n=36) : note_moyenne = 54.37, hono = 35.4, info = 39.9, conf = 37.7

Incertitude : Cette corrélation reflète probablement l'effet confondant d'avoir un site web moderne complet versus un site minimaliste ou inexistant, plutôt qu'un biais direct du critère exclu.

### B-14 · Absence de désavantage global des agences récentes (<10 ans : 66,27 pts contre 65,63 pts pour >=10 ans)

Catégorie : biais · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Contrairement à l'hypothèse d'une pénalisation globale des agences récentes, les 30 sociétés de moins de 10 ans obtiennent une moyenne légèrement supérieure (+0,64 pt) aux 72 sociétés de 10 ans et plus. Leur retard mécanique de -61,1 pts sur le pilier Ancienneté (équivalent à -2,32 pts sur la note globale) est intégralement compensé par de meilleurs scores en Service (+11,7 pts), Honoraires (+4,3 pts) et Information (+3,3 pts). De même, les agences de vente seule (66,08) devancent les agences mixtes vente/location/gestion (62,44).

Preuves : tests_biais.groups.societe_moins_10_ans (n=30) : note_moyenne = 66.27, avis = 69.6, serv = 73.8, hono = 68.6, conf = 49.5, info = 60.9, anc = 29.3 ; tests_biais.groups.societe_10_ans_et_plus (n=72) : note_moyenne = 65.63, avis = 69.1, serv = 62.1, hono = 64.3, conf = 54.3, info = 57.6, anc = 90.4

Incertitude : L'indicateur mesure l'âge de la société (SIREN) et non celui de l'enseigne commerciale ; de plus, il n'isole pas les sociétés créées depuis moins de 2 ans qui souffrent à la fois d'ancienneté quasi nulle et de faible volume d'avis.

### B-15 · Points d'honoraires publiés confirmés pour 11 agences relues (dont 2 avec distinction vente/location sur la mention TTC)

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Sur les 20 agences relues, 8 voient leurs quatre critères d'honoraires intégralement confirmés par le texte PDF ou HTML collecté (y compris des 0/48 sur le payeur pour tamara-immobilier et bg-transactions, et 0/30 TTC pour beemmo). Pour activ-immo et avenir-immobilier-international, le texte confirme également les notes (67/0/0/34) au regard de leur grille de vente dépourvue de mention TTC et de payeur.

Preuves : baremes_relus : 8 agences pleinement confirmées sur les 4 critères (access-properties, agence-du-tanit, tamara-immobilier, nestenn, beemmo, bg-transactions, nc-immobilier, portier-immobilier) ; baremes_relus[activ-immo] et [avenir-immobilier-international] : 67/0/0/34 confirmés sur le barème vente (sans mention TTC ni payeur en vente, bien que TTC figure pour la location)

Incertitude : Pour activ-immo et avenir-immobilier-international, la mention TTC apparaît sur la même page pour la location/gestion mais est absente du barème de vente ; le score 0/30 est donc cohérent s'il ne juge que la grille de transaction vente. Ces constats portent uniquement sur l'échantillon de 20 agences tirées au sort.

### B-16 · Exactitude parfaite des 20 dates de création d'entreprises vérifiées dans le registre officiel (0 écart)

Catégorie : anciennete · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Pour l'ensemble des 20 agences dont le SIREN a pu être vérifié auprès de l'API officielle des entreprises, aucune divergence n'existe entre la date de création publiée par le classement et la date légale du registre. Toutefois, le cas de huinspect (SIREN créé le 13/06/2023 alors que son site revendique plus de 30 ans d'expérience) illustre l'écart possible entre l'âge d'une structure juridique récente et l'antériorité professionnelle revendiquée.

Preuves : registre_entreprises.counts : conforme = 20, registre_injoignable = 11, siren_non_publie = 4 ; registre_entreprises.rows : date_publiee == date_registre pour les 20 lignes 'conforme' ; registre_entreprises.rows[huinspect] : date_registre = 2023-06-13 vs baremes_relus[huinspect].texte_page : 'Depuis plus de 30 ans'

Incertitude : 11 agences de l'échantillon n'ont pas pu être interrogées (HTTPError) et 4 n'ont pas de SIREN publié.

### B-17 · Conformité du recalcul déterministe (124/124), des journaux de lecture et du tirage aléatoire vérifiable

Catégorie : calcul · nature : calcul_reproduit · gravité : info · concerne l’éditeur : non

Le moteur de calcul applique sans erreur de programmation la formule de la méthode v6 à l'ensemble des 124 agences d'Antibes (avec m_ref = 4,47). Les contrôles d'intégrité des plateformes relevées en entier (V-12, V-12a), des journaux de lecture (V-15a à V-15e) et de stabilité temporelle (V-13a à V-13e) ne relèvent aucune anomalie, et l'échantillon d'audit repose sur un tirage aléatoire public vérifiable via drand.

Preuves : resultats_deterministes.recalcul : examined = 124, notes.conforme = 124, divergente = 0, ranks_divergent = 0 ; controles[V-12] : 120 plateformes relevées en entier sans écart au-delà de la tolérance ; V-12a = 0 ; controles[V-15a..V-15e] = 0 et controles[V-13a..V-13e] = 0 ; echantillon : status = tire, drand_round = 34433812, bls_reverified = true, bls_signature_verified_at_draw = true

Incertitude : La conformité des calculs reproductibles et des journaux ne valide pas la véracité des données primaires non publiées (V-6, V-7).

## Points favorables au classement

- Recalcul déterministe 100 % conforme sur les 124 agences (0 note et 0 rang divergents).
- Aucun écart sur les 120 plateformes relevées en entier (V-12 et V-12a à 0) ni sur les journaux de lecture et suivi temporel (V-15* et V-13* à 0).
- Conformité exacte de toutes les 20 dates de création d'entreprises vérifiables dans le registre officiel.
- Absence d'agence de l'éditeur (SARL GESTION CASSINI) dans le classement d'Antibes, écartant un conflit d'intérêts direct local.
- Forte stabilité du top 10 dans tous les tests de sensibilité (9 ou 10 agences sur 10 inchangées).
- Absence de pénalité globale pour les sociétés récentes de moins de 10 ans (moyenne de 66,27 contre 65,63 pour les sociétés de 10 ans et plus).
- Protocole d'échantillonnage aléatoire public et cryptographiquement vérifiable (drand round 34433812, signature BLS re-vérifiée).

## Points défavorables au classement

- 65,3 % des avis comptés (3 930 sur 6 018) n'ont pas de profil précisé ; leur exclusion modifierait 120 rangs sur 124 (jusqu'à 72 places).
- Contradiction entre le texte public et le code sur les arrondis (I-7), modifiant 100 notes sur 124 et 6 rangs.
- Forte sensibilité des rangs intermédiaires aux pondérations (72 à 93 rangs changés à +/-20 %) et à l'ancienneté (111 rangs changés si supprimée).
- Biais structurel important en faveur des réseaux (+11,43 pts) et des agences à fort volume d'avis (+22,44 pts sur les petits volumes), principalement via les critères web formels.
- Données primaires, textes d'avis et dédoublonnage non vérifiables dans les exports publics, avec 14 avis partagés incohérents sur 6 agences (V-7).
- Critère d'ancienneté biaisé par l'absence de dates d'enseigne (0/124 en V-10b), le partage de SIREN sur 15 agences (V-10) et une note neutre de 50 attribuée à 22 agences sans date relevée (V-10d).
- Anomalie de notation sur le barème de lmi-la-mission-immobiliere (0 partout malgré une page /location affichant honoraires TTC et payeur) et 6 barèmes sur 20 impossibles à vérifier par défaut d'extraction ou erreur HTTP.

## Instructions suspectes repérées dans les données


## Limites

- Les données primaires (textes complets des avis, réponses aux avis négatifs, contenu détaillé des autres critères de site) et le dédoublonnage ne sont pas inclus dans le paquet d'audit.
- Seul un échantillon de 35 agences (20 tirées au sort et 15 pour comparabilité d'ancienneté) est vérifié au registre des entreprises, et 11 de ces 35 requêtes ont échoué (HTTPError) en plus de 4 SIREN non publiés.
- La relecture des barèmes porte sur 20 agences (tirage aléatoire), dont 6 n'ont pas livré de texte exploitable (PDF dynamique, document téléchargeable ou erreur HTTP) et 3 n'ont fourni que la page d'accueil sans ses mentions légales.
- Aucune note ou donnée individuelle par agence n'est fournie pour l'ensemble des 124 agences, limitant l'analyse des biais de groupes à des moyennes agrégées.
