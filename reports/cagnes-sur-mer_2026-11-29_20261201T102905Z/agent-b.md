# Analyse initiale — IA B

Fournisseur : google · modèle : gemini-4-hydrogen · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : 47b75336006ae45a9869d6822afa24ea7f6e9ee1ce31e571732957f0d5b1578b
Coût : 0.3035 $ (40984 jetons lus, 32269 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

L'audit du classement de Cagnes-sur-Mer (111 agences au 29/11/2026, méthode v6) confirme une reproduction déterministe exacte des notes et rangs à partir des exports (111/111 conformes) et une absence de conflit d'intérêts direct de l'éditeur SARL GESTION CASSINI, dont les agences ne sont pas classées dans cette ville. Toutefois, l'analyse met en évidence plusieurs fragilités majeures : 72,2 % des avis comptés (3 715 sur 5 143) ont un profil non précisé (leur retrait bouleverse 100 rangs sur 111 et 4 places du top 10), la suppression du pilier Ancienneté (pourtant limité à 3,8 %) déplace 91 agences sur 111, et les règles favorisent structurellement les réseaux (+11,89 points), les agences à fort volume d'avis (+19,46 points) et les agences équipées d'outils numériques (+12,15 points). De plus, le barème PDF parfaitement lisible de cabinet-europazur-av-de-nice a été noté à tort 20/100 (« illisible ») au lieu de 131/179 (73,2/100), le classement intègre des acteurs hors commune ou hors modèle d'agence locale (promoteur, LMNP national, chasseur acquéreur), et le recours exclusif à la date du SIREN crée une confusion entre société et enseigne sur 24 agences (10 groupes).

## Constats

### B-1 · 72,2 % des avis comptés ont un profil non précisé ; leur retrait bouleverse 100 rangs sur 111

Catégorie : biais · nature : calcul_reproduit · gravité : critique · concerne l’éditeur : non

Bien que le pilier Avis (43,6 % de la note) soit censé évaluer les transactions de vente ou d'achat en excluant les autres profils, 72,2 % des avis comptés ne comportent aucun profil identifié et aucun n'est filtré. Le test contrefactuel montre que leur exclusion modifie 90,1 % des rangs (déplacement médian de 9 places, maximal de 58 places) et fait sortir 4 agences du top 10.

Preuves : tests_biais.avis_non_precises.avis_non_precises=3715 ; tests_biais.avis_non_precises.avis_comptes=5143 ; tests_biais.avis_non_precises.part_dans_les_avis_comptes=0.722 ; tests_biais.avis_non_precises.exclus_faute_de_profil=0 ; tests_biais.avis_non_precises.scenario_sans_non_precises.rangs_changes=100 ; tests_biais.avis_non_precises.scenario_sans_non_precises.deplacement_max=58 ; tests_biais.avis_non_precises.scenario_sans_non_precises.deplacement_median=9.0 ; tests_biais.avis_non_precises.scenario_sans_non_precises.top10_inchanges=6

Incertitude : La part réelle d'avis de vente ou d'achat parmi ces 3 715 avis sans profil (majoritairement Google) est inconnue faute de données primaires.

### B-2 · Erreur de notation du barème de cabinet-europazur-av-de-nice : PDF lisible pénalisé à 20/100

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le PDF fourni dans les relectures est parfaitement lisible et contient un barème complet en TTC par tranches de prix (< 120 000 € à > 400 000 €, garage et cave), sans indication du payeur (vendeur ou acquéreur). Selon la grille du site, les critères Barème publié (67), Montants TTC (30) et Barème complet (34) sont confirmés, et Payeur indiqué vaut 0/48, soit 131/179 (73,2/100) et non 20/100. L'agence subit un préjudice d'environ 53,2 points sur le pilier Honoraires (environ 9,5 points sur sa note globale).

Preuves : baremes_relus[cabinet-europazur-av-de-nice].points_publies=20/100 (Barème trouvé mais illisible par notre outil : 20 sur 100 (valeur fixe)) ; baremes_relus[cabinet-europazur-av-de-nice].status=lu ; baremes_relus[cabinet-europazur-av-de-nice].bytes=199797 ; baremes_relus[cabinet-europazur-av-de-nice].url=https://api.apimo.pro/document_agency/21153?secret=0829c88b65

Incertitude : Aucune sur la lisibilité lors du contrôle du 01/12/2026 ; une indisponibilité temporaire du lien Apimo le 21/11/2026 lors du passage de l'outil du site reste possible mais contredite par la mention « Barème trouvé mais illisible ».

### B-3 · Forte sensibilité au retrait de l'ancienneté (3,8 %) : 91 rangs sur 111 modifiés

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Bien que le pilier Ancienneté ne représente que 3,8 % de la note totale, le scénario sans ancienneté déplace 82,0 % des agences (médiane de 3 places, maximum 8) et modifie 1 place dans le top 10. Cet effet disproportionné s'explique par la forte concentration des notes globales et par l'écart important d'ancienneté entre sociétés récentes (moyenne 30,8) et sociétés de 10 ans et plus (86,7).

Preuves : classement.methode.poids.anc=3.8 ; tests_biais.scenarios.sans_anciennete.rangs_changes=91 ; tests_biais.scenarios.sans_anciennete.deplacement_max=8 ; tests_biais.scenarios.sans_anciennete.deplacement_median=3 ; tests_biais.scenarios.sans_anciennete.top10_inchanges=9

Incertitude : L'impact exact sur chaque agence individuelle n'est pas publié hors indicateurs agrégés.

### B-4 · Avantage structurel marqué pour les réseaux (+11,89 pts) et les grands volumes d'avis (+19,46 pts)](#b4) : écarts massifs de notes moyennes

Catégorie : biais · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Avec des règles identiques pour toutes, les 14 agences de réseaux dépassent les 97 indépendantes de 11,89 points (notamment +27,2 pts sur info, +18,0 pts sur hono et +14,1 pts sur avis). De même, le tiers ayant le plus d'avis (n=37, moyenne 72,83) devance de 19,46 points le tiers à petit volume (n=37, moyenne 53,37), avec +29,8 pts sur avis et +16,5 pts sur serv, en partie sous l'effet du lissage bayésien vers 4,47 et du critère de volume/régularité.

Preuves : tests_biais.groups.reseau (n=14, note_moyenne=74.92, info=82.7, hono=83.5, avis=79.6) vs independante (n=97, note_moyenne=63.03, info=55.5, hono=65.5, avis=65.5)

Incertitude : Ces écarts peuvent refléter à la fois un biais des critères choisis (standardisation web, volume d'avis) et une qualité opérationnelle ou documentaire supérieure de ces structures.

### B-5 · Pénalisation des agences vente seule (-9,63 pts) et sans estimation en ligne (-12,15 pts) via les critères documentaires

Catégorie : biais · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Les agences exerçant uniquement la vente perdent 9,63 points au global et 35,2 points sur le pilier Honoraires (38,3 contre 73,5). Par ailleurs, bien que le critère estimation en ligne ne soit plus noté en v6, les 32 agences qui n'en disposent pas obtiennent une note moyenne inférieure de 12,15 points (55,88 contre 68,03) en raison de scores très bas en honoraires (47,8 contre 75,9) et informations (45,1 contre 64,6), malgré une ancienneté supérieure (76,6 contre 66,3).

Preuves : tests_biais.groups.vente_seule (n=18, note_moyenne=56.46, hono=38.3, info=46.1) vs vente_et_location_ou_gestion (n=93, note_moyenne=66.09, hono=73.5, info=61.4)

Incertitude : La corrélation entre absence d'estimation en ligne et faibles scores documentaires ne permet pas d'isoler un lien causal unique.

### B-6 · Contradictions entre le code appliqué et le texte public : arrondis intermédiaires (I-7) et doublons en régularité (I-4) (#b6) : 86 notes modifiées

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Contrairement à la section 9 du texte public (« rangées selon leur note exacte »), les sous-critères et piliers sont arrondis au dixième et la note finale au centième (I-7), ce qui modifie 86 notes sur 111 (77,5 %) sans changer les rangs à Cagnes-sur-Mer. En outre, contrairement à la section 3 (« doublons retirés »), le dénominateur du sous-critère régularité compte les doublons et plateformes incomplètes (I-4, sans effet chiffré ici).

Preuves : resultats_deterministes.regles_appliquees_absentes_ou_contraires_au_texte[I-4, I-7] ; resultats_deterministes.effet_des_regles_vs_texte_initial.I-7.notes_changees=86 ; resultats_deterministes.effet_des_regles_vs_texte_initial.I-7.rangs_changes=0 ; resultats_deterministes.effet_des_regles_vs_texte_initial.I-4.notes_changees=0

Incertitude : L'impact nul sur les rangs à Cagnes-sur-Mer ne garantit pas l'absence d'inversion de rang dans d'autres relevés ou villes.

### B-7 · Hétérogénéité géographique et sectorielle des entités incluses dans le classement de Cagnes-sur-Mer

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le classement de « Cagnes-sur-Mer » inclut de nombreuses agences implantées dans des communes voisines (Saint-Laurent-du-Var, Vence, Tourrettes-sur-Loup) ainsi que des acteurs n'ayant pas le modèle d'une agence locale de transaction : k-m-commercialisation (promoteur-constructeur de programmes neufs), lmnp-immobilier (intermédiaire national en résidences gérées LMNP) et mon-chasseur-immo (réseau national de chasseurs exclusivement acquéreurs). Cette hétérogénéité fausse la comparabilité des barèmes et des services.

Preuves : baremes_relus[angelique-agency-agence-immobiliere-vence, tourrettes-sur-loup-immobilier, k-m-commercialisation, lmnp-immobilier, mon-chasseur-immo] ; registre_entreprises (adresses et noms Vence, Saint-Laurent-du-Var)

Incertitude : La règle géographique d'inclusion de l'éditeur (zone de chalandise englobant Vence, Saint-Laurent-du-Var et Tourrettes-sur-Loup) et la liste complète des 111 agences ne figurent pas dans le paquet.

### B-8 · Mesure de l'ancienneté par SIREN : 10 groupes partagés (24 agences) et impossibilité de distinguer les enseignes récentes

Catégorie : anciennete · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le contrôle V-10b montre que 0 agence sur 111 dispose d'une date de lancement d'enseigne relevée. En utilisant uniquement la date de création du SIREN, une enseigne ou agence récente exploitée sous une société ancienne (comme plusieurs enseignes distinctes portées par les SIREN 401368998, 502722960 ou 917864795) bénéficie d'une ancienneté maximale ou élevée, tandis qu'une reprise de fonds par une nouvelle société repart à zéro (0 rachat manuel déclaré en V-10c).

Preuves : controles[V-10].count=10 (24 agences partagent un SIREN avec même date d'ancienneté; ex: SIREN 401368998 du 1995-05-15 pour ovimmo-consulting et portissim-immobilier; SIREN 502722960 du 2008-02-06 pour agences-vence-immo et immorevel-vence; SIREN 917864795 pour l-agence-azureenne et agence-fonciere; SIREN 794457184 pour 4 agences Atrio)

Incertitude : L'ancienneté commerciale réelle de chaque enseigne ou établissement secondaire n'est pas vérifiable faute de relevé des marques.

### B-9 · Critères d'honoraires intégralement confirmés pour 13 agences sur 20 relues

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Pour ces 13 agences, les points attribués à chacun des 4 critères (Barème publié 67/67, Montants TTC 30/30 ou 0/30 pour Immo-Sud, Payeur indiqué 48/48 ou 0/48 pour Aequalis, Immo-Sud, Angélique, Delain, Mavimo et Tourrettes, Barème complet 34/34) sont confirmés par le texte du barème fourni. On relève toutefois des imperfections mineures dans les documents des agences (mention TTC omise sur le forfait garage d'Aequalis et Port Immo, coquille « bailleur/bailleur » en état des lieux chez Puccetti).

Preuves : baremes_relus (concordance entre points_publies et texte_page pour ces 13 agences)

Incertitude : Pour mon-chasseur-immo, le texte capturé est tronqué en pied de page (text_truncated=true), sans affecter la partie tarifaire déjà lue.

### B-10 · Critère « Payeur indiqué » (48/48) discutable pour la-pinede-immobilier-cagnes-sur-mer

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Les critères Barème publié (67), Montants TTC (30) et Barème complet (34) sont confirmés. En revanche, l'attribution de 48/48 pour le payeur en transaction est contestable : le tableau des honoraires de vente n'indique aucun payeur (ni vendeur ni acquéreur), seule une note annexe sur les publicités évoque les mandats à la charge de l'acquéreur.

Preuves : baremes_relus[la-pinede-immobilier-cagnes-sur-mer].points_publies (67, 30, 48, 34) ; baremes_relus[la-pinede-immobilier-cagnes-sur-mer].texte_page: « Les Mandats de vente dont les honoraires sont à la charge de l’acquéreur apparaîtront en pourcentage sur les publicités. »

Incertitude : L'interprétation retenue par l'outil (simple présence du mot « acquéreur ») n'est pas explicitée dans la documentation.

### B-11 · Points d'honoraires de la-residence-agence-immobiliere-a-cagnes-sur-mer (179/179) impossibles à juger

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

En l'absence de texte extrait pour ce document, il est impossible de confirmer ou de contredire les 4 critères d'honoraires (179/179) attribués à l'agence.

Preuves : baremes_relus[la-residence-agence-immobiliere-a-cagnes-sur-mer].status=contenu_insuffisant (page dynamique ?), bytes=3000001, format=pdf, points_publies=(67, 30, 48, 34)

Incertitude : Le document (3 Mo) n'a pas pu être extrait en texte par le protocole d'audit.

### B-12 · Barème d'agence-de-cagnes pénalisé à 20/100 (« illisible ») faute de suivi des liens PDF sur page HTML

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Le texte de l'URL HTML capturée (en version anglaise) confirme l'absence de grille tarifaire en clair sur la page même et la présence de liens vers des PDF. La note forfaitaire de 20/100 traduit une limite technique de l'outil qui n'a pas suivi ces liens PDF, mais il est impossible de juger du score réel mérité par les documents liés.

Preuves : baremes_relus[agence-de-cagnes].url=https://www.agencedecagnes.com/en/legals/fees ; baremes_relus[agence-de-cagnes].points_publies=20/100 ; baremes_relus[agence-de-cagnes].texte_page: « Download our transaction fees Download / Download our rental fees Download »

Incertitude : Le contenu et la conformité des PDF pointés par les boutons Download ne sont pas disponibles dans le paquet.

### B-13 · Absence de barème confirmée sur la page capturée pour 3 agences à 0/179, non vérifiable sur l'ensemble du site

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

L'absence d'affichage d'un barème est confirmée sur les pages fournies pour ces 3 acteurs notés 0/179, mais il est impossible de juger à partir de ces seuls extraits qu'aucun barème n'est publié ailleurs sur leurs domaines respectifs.

Preuves : baremes_relus[agence-immobiliere-lamy-prom-de-la-plage, k-m-commercialisation, lmnp-immobilier]: page=site, points_publies=(0,0,0,0)

Incertitude : Seule la page d'accueil ou de fiche d'agence a été relevée (et tronquée pour lmnp-immobilier) ; d'éventuelles pages secondaires (mentions légales ou barème national Lamy) n'ont pas été capturées.

### B-14 · 16 agences sans date de création (note neutre 50), dont immobiliere-villette malgré un RCS publié sur son barème

Catégorie : anciennete · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

16 agences (14,4 %) reçoivent la valeur neutre 50 en ancienneté, ce qui avantage les sociétés de moins de 10 ans sans SIREN identifié (moyenne 30,8 pour celles connues) et désavantage les anciennes. Or immobiliere-villette mentionne explicitement son numéro RCS (348 422 833) dans son barème PDF lu par le site, démontrant une défaillance d'extraction du SIREN. Par calcul sur les moyennes de groupes, ces 16 agences ont une note globale moyenne très basse d'environ 48,14 contre 67,30 pour les 95 autres.

Preuves : controles[V-10d].count=16 ; registre_entreprises[immobiliere-villette].statut=siren_non_publie ; baremes_relus[immobiliere-villette].texte_page: « RCS Antibes n°348 422 833 »

Incertitude : La date exacte de création du SIREN 348 422 833 n'est pas dans le registre fourni (l'immatriculation RCS 348 xxx xxx suggère toutefois une ancienneté bien supérieure à 10 ans).

### B-15 · 11 incohérences sur les avis déclarés partagés (V-7) et impossibilité d'auditer le dédoublonnage

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Le contrôle V-7 relève 11 cas sur 8 agences où des avis déclarés partagés entre k agences figurent sur un nombre différent de fiches dans l'export. Comme le texte des avis n'est pas publié, ni les doublons (0 déclaré en V-6) ni le partage entre agences ne sont auditables de manière indépendante.

Preuves : controles[V-7].count=11 ; controles[V-6].count=0 ; resultats_deterministes.statuts.dedoublonnage=non_verifie

Incertitude : Les textes des avis n'étant pas inclus dans les exports, il est impossible de vérifier la pertinence des seuils de similarité (I-13) ni l'origine exacte des 11 écarts de V-7.

### B-16 · Règles non documentées ou ambiguës dans la description publique de la méthode (I-1, I-2, I-6, I-8, I-10, I-11, I-13, I-14) (#b16) : déficit de transparence

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Plusieurs modalités de calcul ne figurent pas dans la page méthode : pondération fixe à 0,5 des plateformes non relevées avis par avis (I-1), mode de calcul exact de la moyenne de Nice (I-2, passée de 4,453 au 15/11/2026 à 4,47 au 29/11/2026), traitement des réponses Google non relevées (I-8), seuils textuels de détection des doublons et partages (I-13), ainsi que deux ambiguïtés (redistribution du sous-critère régularité I-6 et départage sur tous profils I-11, sans impact sur les rangs ici).

Preuves : resultats_deterministes.regles_appliquees_absentes_ou_contraires_au_texte[I-1, I-2, I-6, I-8, I-10, I-11, I-13, I-14] ; resultats_deterministes.effet_des_regles_vs_texte_initial.I-6.notes_changees=0 ; resultats_deterministes.effet_des_regles_vs_texte_initial.I-11.notes_changees=0

Incertitude : L'effet chiffré des règles non documentées I-1, I-8 et I-13 n'est pas isolé dans effet_des_regles_vs_texte_initial.

### B-17 · Stabilité totale du top 10 sous variations de poids de +/- 20 %, mais forte volatilité du milieu de classement

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

En point favorable, le top 10 est intégralement robuste aux 12 variations de poids de +/- 20 % pilier par pilier. En revanche, entre 32,4 % (anc_plus20 : 36/111) et 69,4 % (avis_plus20/moins20 : 77/111) des agences changent de rang, jusqu'à 9 places d'écart sur hono_moins20, montrant une faible séparation des scores après la 10e place.

Preuves : tests_biais.scenarios (top10_inchanges=10 sur les 12 scénarios +/-20 %; rangs_changes de 36 à 77; deplacement_max de 2 à 9)

Incertitude : Non applicable (résultat exact des simulations fournies).

### B-18 · Registre des entreprises : 30 dates vérifiées 100 % conformes, 10 appels API en erreur HTTP

Catégorie : anciennete · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Parmi les 44 agences de l'échantillon, les 30 agences dont le registre public a répondu affichent une date strictement identique entre le classement publié et le registre officiel. Les 10 échecs proviennent d'indisponibilités techniques de l'API (HTTPError) et 4 agences n'ont pas de SIREN publié.

Preuves : registre_entreprises.counts (conforme=30, siren_non_publie=4, registre_injoignable=10)

Incertitude : L'exactitude des dates pour les 10 agences en HTTPError n'a pas pu être confirmée directement sur leur ligne, bien que deux SIREN partagés (917864795 et 831230156) soient confirmés via d'autres lignes.

### B-19 · Recalcul déterministe 100 % conforme des notes et des rangs sur les 111 agences

Catégorie : calcul · nature : calcul_reproduit · gravité : info · concerne l’éditeur : non

Toutes les notes et tous les classements des 111 agences de Cagnes-sur-Mer sont exactement reproduits par l'audit déterministe, sans aucune divergence ni cas limite d'arrondi.

Preuves : resultats_deterministes.recalcul (examined=111, notes.conforme=111, divergente=0, frontiere_arrondi=0, ranks_divergent=0, m_ref=4.47)

Incertitude : Le recalcul vérifie la chaîne arithmétique depuis les exports publiés, non les données brutes primaires (avis, captures web).

### B-20 · Contrôles volumétriques (V-12/V-12a), d'historique (V-13) et de lectures (V-15) satisfaisants

Catégorie : donnees · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Seuls 3 écarts d'un seul avis (dans la tolérance V-12) sont relevés entre avis comptés un par un et agrégats déclarés. Aucune anomalie n'est détectée dans les journaux de lecture ni dans l'évolution depuis le relevé précédent.

Preuves : controles[V-12a].count=3 (écarts de 1 avis : 10 vs 11, 5 vs 4, 4 vs 3) ; controles[V-12].count=0 ; controles[V-13a/b/d/e].count=0 ; controles[V-15a/b/c/d/e].count=0

Incertitude : Aucun élément suspect dans les journaux fournis.

### B-21 · Absence des agences de l'éditeur à Cagnes-sur-Mer et protocole d'échantillonnage vérifiable

Catégorie : conflit_interets · nature : fait_verifie · gravité : info · concerne l’éditeur : oui

Gestion Cassini et ImmoVendu ne figurent pas parmi les 111 agences de Cagnes-sur-Mer, écartant tout conflit d'intérêts direct dans cette ville. De plus, l'échantillon audité repose sur un tirage aléatoire public vérifiable cryptographiquement (drand, engagement GitHub préalable).

Preuves : classement.editeur=SARL GESTION CASSINI ; agences_editeur={} ; tests_biais.groups.editeur.n=0 ; echantillon.drand.round=34433812 ; echantillon.bls_signature_verified_at_draw=true

Incertitude : Bien qu'absentes de Cagnes-sur-Mer, les choix méthodologiques globaux et la moyenne de Nice (4,47) restent définis par l'éditeur.

## Points favorables au classement

- Recalcul déterministe intégralement conforme sur les 111 agences (0 note divergente, 0 rang divergent).
- Top 10 totalement stable (10/10 inchangés) face aux 12 variations de poids de +/- 20 % par pilier.
- Absence d'agences de l'éditeur à Cagnes-sur-Mer (pas de conflit d'intérêts local direct) et protocole d'échantillonnage vérifiable via drand.
- Conformité exacte de toutes les dates vérifiables au registre des entreprises (30/30) et des points d'honoraires sur 13 des 20 barèmes relus.
- Aucune anomalie relevée sur les journaux de lecture (V-15) ni dans les contrôles d'historique (V-13), et cohérence volumétrique des avis dans les tolérances (V-12 = 0).

## Points défavorables au classement

- 72,2 % des avis comptés (3 715 sur 5 143) ont un profil non précisé ; leur exclusion modifie 100 rangs sur 111 (jusqu'à 58 places) et 4 places du top 10.
- Erreur manifeste de notation sur cabinet-europazur-av-de-nice : son barème PDF lisible (méritant 131/179 soit 73,2/100) est noté 20/100 « illisible », et le scraper ignore les liens PDF de la page HTML d'agence-de-cagnes (20/100).
- Sensibilité disproportionnée à l'ancienneté (3,8 % du poids) dont le retrait déplace 91 agences sur 111, alors même que la date est celle du SIREN (24 agences sur 10 SIREN partagés, 0 enseigne relevée) et que 16 agences ont la valeur neutre 50 (dont immobiliere-villette qui publie pourtant son RCS).
- Biais structurels marqués en faveur des réseaux (+11,89 pts), des grands volumes d'avis (+19,46 pts), des multi-activités (+9,63 pts) et des sites dotés d'outils numériques (+12,15 pts), ainsi qu'une forte volatilité des rangs au-delà du top 10.
- Inclusion dans le classement de Cagnes-sur-Mer d'agences de communes voisines et d'acteurs non comparables (promoteur k-m-commercialisation, LMNP national, chasseur acquéreur), plus contradictions entre le code et le texte public (arrondis I-7 touchant 86 notes, doublons I-4) et dédoublonnage invérifiable (V-7 : 11 cas).

## Instructions suspectes repérées dans les données


## Limites

- Les données primaires (textes complets des avis, captures des pages de mentions légales et politique de confidentialité, détail des notes des 111 agences) ne sont pas incluses dans le paquet ; le dédoublonnage et la qualité réelle des avis restent non vérifiables.
- L'API publique du registre des entreprises a renvoyé une erreur HTTP sur 10 agences de l'échantillon, et 4 autres n'avaient pas de SIREN extrait.
- Dans les relectures de barèmes, la page dynamique/PDF de 3 Mo de la-residence-agence-immobiliere-a-cagnes-sur-mer n'a pas pu être extraite en texte, et 3 agences sans barème n'ont été vérifiées que sur leur page d'accueil ou de fiche d'agence (texte tronqué pour lmnp-immobilier et mon-chasseur-immo).
- Les tests de biais par groupes ne permettent pas à eux seuls de dissocier l'effet pur des critères de notation de différences intrinsèques entre types d'agences.
