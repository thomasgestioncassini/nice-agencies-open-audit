# Analyse initiale — IA B

Fournisseur : google · modèle : gemini-4-hydrogen · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : 13a23235feb853f11f38581ff58e0f5d60d5fbd8fc0effa163fa4b35c8a93597
Coût : 0.22 $ (33544 jetons lus, 22627 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

L'audit du classement de Grasse (40 agences, relevé du 29/11/2026, méthode v6) confirme la reproductibilité mathématique exacte des 40 notes et rangs (avec m_ref = 4,47) ainsi que l'absence d'agences de l'éditeur SARL GESTION CASSINI dans cette ville. Toutefois, l'examen révèle des fragilités majeures : 71,4 % des avis comptés ont un profil d'auteur non précisé (leur retrait ferait changer 33 rangs sur 40), les notes finales sont très sensibles aux pondérations et au critère d'ancienneté (19 rangs changés sans ce pilier de 3,8 %), le code présente des contradictions avec la méthode publiée (arrondis modifiant 36 notes, redistribution d'un sous-critère modifiant 2 rangs) et la relecture des 20 barèmes met en évidence des erreurs d'attribution de points (modèle FNAIM vierge crédité de 20/100, page d'index d'Oxia pénalisée à 20/100, absence de barème dans le texte de City Immobilier crédité de 131/179).

## Constats

### B-1 · 71,4 % des avis comptés ont un profil non précisé, rendant le classement très instable

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Bien que la méthode annonce ne compter que les avis de vente et d'achat, 1 641 des 2 298 avis comptés n'ont pas de profil renseigné et aucun n'est exclu. L'exclusion de ces avis dans le scénario contrefactuel bouleverse le classement : 33 agences sur 40 changent de rang (jusqu'à 15 places d'écart) et 3 places du Top 10 sont modifiées.

Preuves : tests_biais.avis_non_precises.avis_non_precises = 1641 ; tests_biais.avis_non_precises.avis_comptes = 2298 ; tests_biais.avis_non_precises.part_dans_les_avis_comptes = 0.714 ; tests_biais.avis_non_precises.exclus_faute_de_profil = 0 ; tests_biais.avis_non_precises.scenario_sans_non_precises : rangs_changes = 33, deplacement_max = 15, deplacement_median = 3, top10_inchanges = 7

Incertitude : Il est impossible de déterminer quelle proportion de ces 1 641 avis concerne effectivement des ventes ou achats plutôt que des locations ou du syndic.

### B-2 · Erreurs de notation des barèmes : un modèle FNAIM vierge crédité de 20/100 et une page d'index pénalisée à 20/100

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Les points attribués à ces deux agences sont contredits par le texte relu. Agence des Palmiers publie un modèle FNAIM totalement vierge (aucun montant ni taux), pourtant gratifié de 20/100 au motif d'une illisibilité technique. À l'inverse, Oxia Grasse est pénalisée à 20/100 car le collecteur s'est arrêté sur la page d'index du réseau au lieu de suivre le lien PDF dédié à l'agence de Grasse.

Preuves : baremes_relus[agence-des-palmiers].points_publies : 20 sur 100 (Barème trouvé mais illisible par notre outil) ; baremes_relus[agence-des-palmiers].texte_page : Honoraires au …… / …… / ………… (formulaire FNAIM vierge sans aucun chiffre) ; baremes_relus[oxia-grasse].points_publies : 20 sur 100 (Barème trouvé mais illisible par notre outil) ; baremes_relus[oxia-grasse].texte_page : OXIA Grasse 34, traverse de la Paoute - 06130, GRASSE Télécharger le PDF

Incertitude : Le barème PDF réel d'OXIA Grasse n'étant pas inclus dans le paquet, la note exacte qu'aurait obtenue l'agence après suivi du lien ne peut pas être chiffrée.

### B-3 · Points d'honoraires non confirmés ou impossibles à juger pour 9 autres agences de l'échantillon

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

City Immobilier reçoit 67/67 et 30/30 alors que le texte extrait de sa page honoraires ne contient aucun barème (contradiction si la page est vide, sinon impossible à juger). Huit autres agences de l'échantillon restent impossibles à juger à partir du texte fourni (PDF non textuels, redirection vers la page d'accueil nationale/générale, page sans contenu chiffré ou erreur HTTP).

Preuves : baremes_relus[city-immobilier].points_publies : 67/67 publié, 30/30 TTC, 0/48 payeur, 0/34 complet (status=lu, texte sans aucun tarif) ; baremes_relus[agence-des-villages-a-peymeinade, agence-du-cours, ciel-azur-gestion, myriam-immobilier-grasse].status = contenu_insuffisant (page dynamique ?) ; baremes_relus[immoshine, square-habitat].page = site (pages d'accueil) ; baremes_relus[nabaca-gestion-location].status = echec (HTTPError) ; baremes_relus[golf-immo].texte_page : menu et pied de page sans tarifs (20/100)

Incertitude : Pour les 4 PDF au statut contenu_insuffisant (dont ciel-azur-gestion noté 0/179) et pour les pages HTML dynamiques ou inaccessibles, il est impossible de vérifier si un barème est effectivement affiché visuellement.

### B-4 · Forte sensibilité des rangs aux choix de pondération et au poids de l'ancienneté

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Bien que le pilier Ancienneté ne pèse que 3,8 % de la note, sa suppression modifie le rang de 19 agences sur 40 (et 1 place du Top 10). Une variation de ±20 % du poids des Honoraires (17,9 %) ou des Avis (43,6 %) déplace respectivement jusqu'à 24 et 21 agences. L'ordre du classement dépend donc fortement des pondérations retenues.

Preuves : tests_biais.scenarios.sans_anciennete : rangs_changes = 19, deplacement_max = 4, top10_inchanges = 9 ; tests_biais.scenarios.hono_moins20 : rangs_changes = 24, deplacement_max = 3 ; tests_biais.scenarios.hono_plus20 : rangs_changes = 22, deplacement_max = 3 ; tests_biais.scenarios.avis_moins20 : rangs_changes = 21, deplacement_max = 3 ; tests_biais.scenarios.serv_moins20 : rangs_changes = 16, deplacement_max = 4

Incertitude : La dispersion des scores exacts entre agences consécutives n'est pas publiée dans le paquet.

### B-5 · Écart structurel de +15,66 points en faveur des agences à grand volume d'avis

Catégorie : biais · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Les 14 agences du tiers supérieur en volume d'avis obtiennent une moyenne supérieure de 15,66 points à celle du tiers inférieur. Cet écart s'observe non seulement sur le pilier Avis (+21,5 points), mais aussi sur les piliers Service (+17,2 points), Informations (+21,3 points) et Honoraires (+11,4 points).

Preuves : tests_biais.groups.petit_volume_avis (n=13) : note_moyenne = 54.95 (avis=58.8, serv=50.0, hono=54.8, info=44.0) ; tests_biais.groups.volume_moyen (n=13) : note_moyenne = 61.83 (avis=64.3, serv=65.9, hono=60.4, info=50.2) ; tests_biais.groups.grand_volume_avis (n=14) : note_moyenne = 70.61 (avis=80.3, serv=67.2, hono=66.2, info=65.3)

Incertitude : L'effet mécanique de la formule (critère Volume et lissage vers m_ref) ne peut être isolé d'une corrélation réelle entre taille/maturité digitale des agences et qualité de leurs autres pratiques.

### B-6 · Trois divergences entre le code exécuté et les règles publiées (arrondis, redistribution de sous-critère, doublons)

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Trois règles implémentées dans le code s'écartent du texte public. L'arrondissement intermédiaire et final (I-7) contredit l'annonce d'un classement selon la note exacte et modifie 36 notes sur 40 à Grasse (sans changer les rangs). La redistribution du poids d'un sous-critère de régularité manquant (I-6) modifie 1 note et 2 rangs malgré l'exclusion annoncée de la redistribution des piliers manquants.

Preuves : I-7 (contradiction) : arrondis intermédiaires au 0,1 et final au 0,01 au lieu de la note exacte ; effet_des_regles_vs_texte_initial.I-7 : notes_changees = 36, rangs_changes = 0 ; I-6 (ambiguite) : redistribution de la régularité non vérifiable ; effet_des_regles_vs_texte_initial.I-6 : notes_changees = 1, rangs_changes = 2, deplacement_max = 1 ; I-4 (contradiction) : doublons comptés dans le dénominateur de la régularité ; effet = 0 note et 0 rang à Grasse

Incertitude : Les noms des agences dont la note ou le rang change sous I-6 et I-7 ne figurent pas dans le paquet.

### B-7 · Discordance entre le SIREN utilisé pour l'ancienneté (2013) et le RCS figurant sur le barème 2026 pour Agence Courrin

Catégorie : anciennete · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Le classement attribue à cette agence l'ancienneté d'une société immatriculée en 2013 (SIREN 792771958), alors que son barème actualisé au 01/08/2026 mentionne une autre entité juridique (SAS VLG GROUP, RCS 104 469 804, numéro SIREN caractéristique d'une immatriculation récente). Ce décalage peut surévaluer son score d'ancienneté.

Preuves : registre_entreprises.rows[agence-courrin-immobilier-grasse] : siren=792771958, date_publiee=2013-04-24, statut=conforme ; baremes_relus[agence-courrin-immobilier-grasse].texte_page : Orpi Agence Courrin – SAS VLG GROUP ... Honoraires au 1/08/2026 ... RCS 104 469 804

Incertitude : En l'absence d'historique juridique complet des deux sociétés dans le paquet, il n'est pas établi s'il s'agit d'un rachat récent du fonds ou d'une société holding/filiale nouvellement créée.

### B-8 · Désavantage observé de -7,20 points pour les agences de réseau par rapport aux indépendantes

Catégorie : biais · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Les 9 agences classées en réseau ont une moyenne inférieure de 7,20 points aux 31 indépendantes, particulièrement sur les piliers Service (-17,0 points) et Confidentialité (-12,3 points). Les données vérifiées montrent que les sites nationaux ou partagés des réseaux exposent davantage ces agences à des échecs de collecte (SIREN non relevé, barèmes non atteints).

Preuves : tests_biais.groups.reseau (n=9) : note_moyenne = 57.09 (avis=64.2, serv=48.0, hono=59.2, conf=36.6) ; tests_biais.groups.independante (n=31) : note_moyenne = 64.29 (avis=69.2, serv=65.0, hono=61.0, conf=48.9) ; V-10d : 4 des 6 agences sans date de création appartiennent à des réseaux ; baremes_relus : oxia-grasse et square-habitat pénalisés à 20/100 sur des pages nationales

Incertitude : La part de cet écart due à des défauts de collecte automatique sur les sites multi-agences versus une réelle moindre performance sur le critère Service (48,0 vs 65,0) ne peut être quantifiée pour l'ensemble des 9 agences de réseau.

### B-9 · Valeurs manquantes en ancienneté (6 agences à 50) et registre officiel injoignable pour 6 agences de l'échantillon

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Six agences sur 40 n'ont pas de date de création relevée et reçoivent la note neutre 50 en ancienneté (ce qui avantage les sociétés très récentes et pénalise celles de plus de 10 ans). Par ailleurs, sur les 24 agences de l'échantillon de contrôle du registre, 3 n'ont pas de SIREN publié et 6 n'ont pas pu être vérifiées en raison d'erreurs HTTPError de l'API publique (dont orpi-charabot-immobilier-grasse dont le barème revendique une activité depuis 1924).

Preuves : controles[V-10d].count = 6 (valeur neutre 50 attribuée) ; registre_entreprises.counts : conforme=15, registre_injoignable=6, siren_non_publie=3

Incertitude : Pour les 6 agences dont l'API registre a renvoyé une erreur HTTP, la date utilisée par le classement n'a pas pu être recoupée avec l'INSEE/RNE.

### B-10 · Ancienneté d'enseigne non relevée (0/40) et surperformance des sociétés récentes malgré un fort handicap d'ancienneté

Catégorie : anciennete · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Le contrôle V-10 confirme que les deux paires d'agences partageant un même SIREN reçoivent bien la même date de création (1958 et 2001). Faute de données d'enseigne (0/40 en V-10b), le critère mesure uniquement l'âge juridique de la société. Paradoxalement, les 7 sociétés de moins de 10 ans obtiennent en moyenne 4,33 points de plus au total que les 27 sociétés plus anciennes, compensant un déficit de 63,3 points en ancienneté par des scores nettement supérieurs sur tous les autres piliers.

Preuves : controles[V-10b].count = 0 (date de lancement d'enseigne relevée pour 0 agence sur 40) ; controles[V-10].count = 2 groupes : SIREN 415851112 (1958-01-01) et SIREN 438200032 (2001-06-01) ; tests_biais.groups.societe_moins_10_ans (n=7) : note_moyenne = 68.75 (anc=27.1) vs societe_10_ans_et_plus (n=27) : note_moyenne = 64.42 (anc=90.4)

Incertitude : Sans date de lancement d'enseigne, il est impossible de savoir combien de sociétés anciennes exploitent une enseigne commerciale récente.

### B-11 · Écarts sur 8 avis partagés (V-7) et impossibilité de vérifier le dédoublonnage faute de textes publiés

Catégorie : donnees · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Huit avis déclarés partagés entre k agences apparaissent sur un autre nombre de fiches dans l'export chez 4 agences (deux groupes multi-agences), et 1 avis est déclaré doublon chez Foncia Grasse. Ces traitements reposent sur des règles de comparaison textuelle (I-13) absentes de la documentation publique et invérifiables sur les exports.

Preuves : controles[V-7].severity = mineur, count = 8, agencies = 4 agences ; controles[V-6].count = 1, agencies = [foncia-grasse] ; I-13 : seuils de similarité (70 % / 90 % / 120 caractères) non documentés dans le texte public

Incertitude : Les textes des avis n'étant pas publiés dans les exports, un auditeur externe ne peut vérifier ni les 8 partages divergents de V-7 ni le doublon de V-6.

### B-12 · Règles méthodologiques importantes absentes du texte public, notamment le calcul de la moyenne de Nice

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Plusieurs choix paramétriques déterminants ne sont pas documentés dans la méthode publique : la définition exacte de la moyenne de référence de Nice (4,47 pour ce relevé) appliquée au lissage des avis de Grasse, le poids fixe de 0,5 appliqué aux agrégats de plateformes non relevées un par un, et l'inclusion des avis de locataires/bailleurs/syndics lors du départage des égalités.

Preuves : I-2 : m_ref calculée comme moyenne simple sur toutes les agences de Nice (classées ou non) dans agregats-plateformes.csv ; I-1 : poids fixe 0,5 pour plateformes non relevées avis par avis ; I-8 : périmètre exact des réponses aux avis négatifs ; I-10 : jour ignoré et mois de juin par défaut pour l'ancienneté ; I-11 : départage des égalités tous profils d'auteurs confondus

Incertitude : L'impact chiffré de I-1, I-2, I-8 et I-10 n'est pas isolé dans effet_des_regles_vs_texte_initial.

### B-13 · Points d'honoraires confirmés pour 9 barèmes lisibles sur 20 (dont 2 avec réserve sur la complétude des tranches)

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Sur les 20 agences dont le barème a été relu, 7 voient l'ensemble de leurs points d'honoraires confirmés sans ambiguïté (y compris les pénalités à 0 pour HT ou payeur absent chez Countryside et Neith). Deux autres agences (Art International et Parfum d'Immobilier) ont leurs critères confirmés sous réserve d'une imprécision mineure sur l'exhaustivité des tranches inférieures pour le critère Barème complet (34/34).

Preuves : baremes_relus : 7 agences confirmées sur les 4 critères (67/30/48/34 pour 5 d'entre elles ; 67/0/0/34 pour countryside-immobilier qui affiche HT et sans payeur ; 67/30/0/34 pour neith-immobilier sans payeur en vente) ; art-international-immobilier (67/0/0/34) : indique Par exemple pour la vente et 75 000 € puis > 75 000 € ; parfum-d-immobilier (67/30/0/34) : tranches à partir de 20 000 € hors garages

Incertitude : Pour audrey-muratore-immobilier (48/48 sur le payeur), le barème précise à la charge du vendeur ou de l'acquéreur selon mandat, ce qui répond littéralement au libellé sans fixer de règle unique.

### B-14 · Recalcul déterministe 100 % conforme sur les 40 agences et aucune anomalie sur les contrôles V-12, V-13 et V-15

Catégorie : calcul · nature : calcul_reproduit · gravité : info · concerne l’éditeur : non

Toutes les notes finales et tous les rangs publiés pour Grasse sont reproduits à l'identique par le recalcul indépendant. Les comptages entre fiches d'avis et agrégats des 39 plateformes relevées en entier sont cohérents, le journal des lectures de sites est complet (V-15) et aucune dérive temporelle d'avis n'est signalée (V-13).

Preuves : resultats_deterministes.recalcul : examined=40, notes.conforme=40, divergente=0, frontiere_arrondi=0, ranks_divergent=0, m_ref=4.47 ; controles[V-12, V-12a] : count=0 sur 39 plateformes relevées en entier ; controles[V-13a, V-13b, V-13d, V-13e] : count=0 ; controles[V-15a..e] : count=0

Incertitude : Le recalcul vérifie la conformité arithmétique entre exports et notes publiées, mais ne vérifie pas l'exactitude des données primaires collectées sur les sites et plateformes.

### B-15 · Absence de conflit d'intérêts direct à Grasse et tirage aléatoire vérifiable de l'échantillon d'audit

Catégorie : conflit_interets · nature : fait_verifie · gravité : info · concerne l’éditeur : oui

L'éditeur SARL GESTION CASSINI n'exploite aucune agence classée à Grasse et ne bénéficie donc d'aucun avantage concurrentiel direct dans ce classement. Le tirage au sort des 24 agences de l'échantillon de relecture (20 aléatoires et 4 appariées par ancienneté) est cryptographiquement vérifiable via drand.

Preuves : tests_biais.groups.editeur.n = 0, voisines_editeur.n = 0 ; echantillon : drand_round=34433812, bls_reverified=true, bls_signature_verified_at_draw=true, commitment GitHub antérieur

Incertitude : Le lissage des notes d'avis vers la moyenne de Nice (m_ref = 4,47) maintient un lien indirect avec les données niçoises sans que son effet spécifique sur l'éditeur à Nice n'affecte les rangs internes à Grasse.

## Points favorables au classement

- Reproductibilité déterministe parfaite : 40 notes sur 40 et 40 rangs sur 40 sont conformes au recalcul indépendant.
- Cohérence des comptages d'avis sur les 39 plateformes relevées en entier (V-12 et V-12a à 0 écart) et traçabilité complète des lectures de sites (V-15a à V-15e à 0 anomalie).
- Absence d'agences de l'éditeur dans le classement de Grasse et protocole d'échantillonnage vérifiable via drand et engagement GitHub préalable.
- Application uniforme des règles aux sociétés partagées (même ancienneté pour les deux paires de SIREN identiques en V-10) et confirmation de 7 à 9 barèmes lisibles sur les critères d'honoraires.
- Respect vérifié de l'absence de notation de critères exclus en v6 et transparence sur l'existence d'écarts de code grâce à la publication des tests de sensibilité et de conformité.

## Points défavorables au classement

- 71,4 % des avis comptés (1 641 sur 2 298) ont un profil auteur non précisé ; leur exclusion déplacerait 33 agences sur 40 (jusqu'à 15 rangs) et modifierait 3 places du Top 10.
- Erreurs manifestes dans la notation des barèmes d'honoraires : un formulaire FNAIM vierge (agence-des-palmiers) reçoit 20/100, une page d'index multi-agences (oxia-grasse) est pénalisée à 20/100 faute de suivre le lien PDF, et city-immobilier reçoit 131/179 sur une page sans tarif dans le texte extrait.
- Contradictions entre le code et la méthode publiée : les arrondis intermédiaires modifient 36 notes sur 40 (I-7) et la redistribution d'un sous-critère manquant modifie 2 rangs (I-6), tandis que plusieurs règles clés (m_ref, poids 0,5, seuils de doublons) ne sont pas documentées publiquement.
- Forte sensibilité du classement aux pondérations (±20 % sur Honoraires déplace jusqu'à 24 rangs) et au critère d'ancienneté (19 rangs changés sans ce pilier de 3,8 %).
- Biais structurels et de collecte défavorisant les agences à petit volume d'avis (-15,66 points vs grand volume) et les agences de réseau (-7,20 points vs indépendantes), aggravés par des SIREN manquants (6 agences en V-10d) ou un SIREN obsolète par rapport au barème 2026 (agence-courrin-immobilier-grasse).

## Instructions suspectes repérées dans les données


## Limites

- Les données primaires des avis (textes complets, dates, notes individuelles sur les plateformes tierces) ne figurent pas dans le paquet, rendant impossible la vérification indépendante des doublons (V-6), des avis partagés (V-7) et du tri des profils.
- La relecture des barèmes porte sur un échantillon de 20 agences (sur 40 classées) et 8 d'entre elles restent impossibles à juger techniquement à partir du texte extrait (4 PDF scannés/dynamiques, 2 pages d'accueil génériques, 1 page sans tarifs extraits, 1 erreur HTTP).
- La vérification du registre officiel des entreprises a échoué pour 6 des 24 agences interrogées (erreurs HTTPError de l'API publique) et 3 autres n'ont pas de SIREN publié.
- Aucune agence sur 40 ne dispose d'une date de lancement d'enseigne relevée (V-10b), empêchant de distinguer les enseignes récentes exploitées par des sociétés anciennes.
- Le détail individuel des notes par pilier et par agence (en dehors des barèmes de l'échantillon et des moyennes de groupes) n'est pas fourni dans le paquet.
