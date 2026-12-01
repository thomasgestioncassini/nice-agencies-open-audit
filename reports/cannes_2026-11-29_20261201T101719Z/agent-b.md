# Analyse initiale — IA B

Fournisseur : google · modèle : gemini-4-hydrogen · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : fca2e89cb1ab9f291f7b5313207683a966359a1e873fc6a9013241989d263296
Coût : 0.2309 $ (41197 jetons lus, 22546 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

L'audit du classement de Cannes (237 agences, relevé du 29/11/2026, méthode v6) confirme la reproduction déterministe exacte des notes et des rangs à partir des données exportées (237/237 conformes) et l'absence de conflit d'intérêts direct (aucune agence de l'éditeur SARL GESTION CASSINI n'étant classée à Cannes). En revanche, l'audit met en évidence des anomalies critiques et majeures : des contradictions directes dans la notation des barèmes d'honoraires relus (jusqu'à 179/179 points attribués sur des pages sans barème, 20/100 sur des PDF pourtant lisibles, et des erreurs d'entités ou de documents), une dépendance massive à 71,2 % d'avis sans profil précisé (bouleversant 97,5 % des rangs s'ils étaient exclus), une forte instabilité des classements aux pondérations et à l'ancienneté, des écarts entre le code exécuté et le texte public (184 notes modifiées), ainsi qu'une vérification incomplète des dates d'ancienneté au registre officiel (35,8 % des agences contrôlées non vérifiables).

## Constats

### B-1 · Attribution de points élevés ou maximaux d'honoraires sur des pages vides de barème

Catégorie : honoraires · nature : fait_verifie · gravité : critique · concerne l’éditeur : non

Pour nat-immo (179/179) et alex-immobilier (131/179), la page archivée ne comporte qu'un gabarit Apimo sans aucun tarif, pourcentage TTC, payeur ni tranche de prix. Tous les critères positifs publiés (4/4 pour nat-immo ; barème publié, TTC et complet pour alex-immobilier) sont contredits par le texte relu, seul le 0/48 sur le payeur d'alex-immobilier étant confirmé.

Preuves : baremes_relus[nat-immo]: 67/67, 30/30, 48/48, 34/34 (179/179) publiés pour https://natimmo.fr/en/legals/fees (status: lu, text_truncated: false) ne contenant aucun barème ; baremes_relus[alex-immobilier]: 67/67, 30/30, 0/48, 34/34 (131/179) publiés pour https://alex-immobilier.com/en/legals/fees (status: lu, text_truncated: false) ne contenant aucun barème

Incertitude : L'URL relue est la version anglaise Apimo (/en/legals/fees) ; il n'est pas exclu qu'un barème existe sur une page française non archivée ici, mais d'après le texte fourni ces points sont formellement contredits.

### B-2 · Erreurs d'identification d'agences et de documents lors de l'évaluation des barèmes

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Quatre agences tirées aléatoirement (toutes sans SIREN publié) présentent des anomalies d'entité ou de source. Notamment, valerie-tocanier-immobilier apparaît comme une agente commerciale mandataire d'ERA CP Immobilier et non comme une agence distincte, et home-clefs-properties s'est vu attribuer 20/100 ('barème illisible') sur la base d'un document locatif anglais en livres sterling hors périmètre français.

Preuves : baremes_relus[valerie-tocanier-immobilier]: 20/100 sur https://www.erafrance.com/agence-immobiliere-le-cannet-146 (ERA CP IMMOBILIER, où Valérie TOCANIER est listée comme conseillère RSAC 883411639 EI, alors que era-cp-immobilier existe aussi dans V-10d) et statut siren_non_publie ; baremes_relus[home-clefs-properties]: 20/100 sur https://homeclefsproperties.com/uploads/websites/918/cms/dolcevita_fees.pdf (barème locatif britannique en £ de Dolce Vita Limited, Londres, sans vente française) et statut siren_non_publie ; baremes_relus[ajc-immobilier-cannes]: 20/100 sur https://lerbyrealestate.com/en/legals/fees (page multi-agences avec Easy Home Riviera Mougins renvoyant à un PDF non extrait) et statut siren_non_publie ; baremes_relus[croix-des-gardes-immobilier]: page https://cannes-realestate.com/en/legals/fees affichant le nom Estate 919 et statut siren_non_publie

Incertitude : Pour croix-des-gardes-immobilier, il peut s'agir d'un changement d'enseigne non répercuté ; pour valerie-tocanier-immobilier, l'outil de relecture a capturé une page vitrine sans barème visible dans la portion lue.

### B-3 · Contradictions de notation des honoraires sur quatre autres barèmes lisibles

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Sur les 20 agences relues, 4 autres présentent des notations contredites par le texte intégral extrait : deux agences (Marclé et Héracl'Immo) sont injustement plafonnées à 20/100 alors que leurs PDF sont lisibles (avec toutefois de légers trous de 1 000 € entre tranches dans le texte d'Héracl'Immo) ; à l'inverse, Mellone Gastaldi Properties (48/48 payeur) et Croix des Gardes / Estate 919 (30/30 TTC) reçoivent le maximum sur des mentions absentes pour la vente.

Preuves : baremes_relus[agence-immobiliere-cannes-marcle]: 20/100 'illisible' alors que le PDF Apimo (status: lu, text_truncated: false) expose clairement 6% TTC vente, minimum 10 000 € TTC, à charge vendeur ou acquéreur selon accord ; baremes_relus[heracl-immo]: 20/100 'illisible' alors que le PDF Apimo (status: lu, text_truncated: false) détaille 4 tranches TTC (7%, 6%, 5%, 4%) et indique le payeur prévu au mandat ; baremes_relus[mellone-gastaldi-properties]: 48/48 sur 'Payeur indiqué' alors que le PDF complet ne mentionne le payeur que pour la location et jamais pour la transaction vente ; baremes_relus[croix-des-gardes-immobilier]: 30/30 sur 'Montants TTC' alors que le texte de vente (10000.00 €, 7.00 %, 5.00 %) ne précise pas TTC ou HT (TTC n'apparaît que pour les frais locataires)

Incertitude : Pour agence-immobiliere-cannes-marcle et heracl-immo, les espacements atypiques entre lettres dans les PDF ont pu faire échouer l'extracteur automatique initial de l'éditeur.

### B-4 · Poids critique des avis sans profil précisé (71,2 % des avis comptés), rendant le classement très sensible à une hypothèse non vérifiée

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Plus de sept avis comptabilisés sur dix ne comportent pas d'indication explicite de profil (vente/achat), mais sont intégralement retenus dans les piliers Avis et Service. Comme 77,2 % des agences classées (183/237) exercent également la location ou la gestion, des avis relatifs à ces activités peuvent fausser la note, et l'exclusion de ces avis non précisés déplacerait 231 agences sur 237 jusqu'à 122 rangs (4 sorties du top 10).

Preuves : tests_biais.avis_non_precises: avis_non_precises=8098, dont_comptes=8098 sur avis_comptes=11366 (part_dans_les_avis_comptes=0.712), exclus_faute_de_profil=0 ; tests_biais.avis_non_precises.scenario_sans_non_precises: rangs_changes=231 sur 237 (97,5 %), deplacement_median=16, deplacement_max=122, top10_inchanges=6 ; tests_biais.groups.vente_et_location_ou_gestion: n=183 agences sur 237 exercent aussi la location ou la gestion

Incertitude : Le test contrefactuel exclut tous les avis non précisés, alors qu'une partie réelle d'entre eux concerne effectivement des ventes ou achats ; l'ampleur exacte des avis hors transaction (location, gestion, syndic) reste inconnue faute de textes publiés.

### B-5 · Écarts et contradictions entre les règles codées et la méthode publiée (184 notes et 24 rangs modifiés à Cannes + écart non mesuré sur I-1/I-2/I-8/I-13/I-14) 

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le code exécuté s'écarte sur plusieurs points du texte public v6 : l'arrondi intermédiaire des piliers et le classement selon la note arrondie au centième (I-7) modifient 183 notes et 18 rangs (même si le top 10 reste inchangé), tandis que la redistribution du poids de la régularité absente (I-6) déplace jusqu'à 8 rangs sur 11 agences. Au total, 24 agences changent de rang par rapport à une lecture littérale du texte.

Preuves : resultats_deterministes.regles_appliquees_absentes_ou_contraires_au_texte: I-4 (contradiction, doublons comptés dans le dénominateur de régularité), I-6 (ambiguïté, redistribution de 15% d'un sous-critère), I-7 (contradiction, tri sur note arrondie au centième au lieu de la note exacte), I-11 (ambiguïté, départage tous profils confondus inclus locataires/syndic + ordre interne base en dernier recours) ; resultats_deterministes.effet_des_regles_vs_texte_initial: ensemble notes_changees=184/237 (77,6 %), rangs_changes=24/237 (10,1 %), deplacement_max=8 ; dont I-7 (183 notes, 18 rangs) et I-6 (2 notes, 11 rangs, max 8)

Incertitude : Le paquet ne chiffre pas l'impact isolé des règles non documentées I-1, I-2, I-8, I-10 et I-13 par rapport à d'autres variantes possibles.

### B-6 · Forte instabilité du classement aux choix de pondération et effet disproportionné du critère d'ancienneté

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

En raison d'une forte concentration des scores globaux autour de la moyenne (62,7), le classement est très instable : toute variation de ±20 % du poids d'un seul pilier modifie le rang de 61,6 % à 88,2 % des agences. Le cas le plus frappant est le pilier Ancienneté : bien qu'il ne pèse que 3,8 % de la note, sa suppression (sans_anciennete) bouleverse 221 rangs sur 237 (jusqu'à 19 places et 2 changements dans le top 10).

Preuves : tests_biais.scenarios.sans_anciennete: rangs_changes=221/237 (93,2 %), deplacement_max=19, deplacement_median=4, top10_inchanges=8 alors que methode.poids.anc=3.8 % ; tests_biais.scenarios.avis_moins20 / avis_plus20: 209 et 197 rangs changés, max 23 et 22, médian 3, top10_inchanges=8 et 9 ; tests_biais.scenarios.hono_moins20 / hono_plus20: 193 et 191 rangs changés, max 19 et 17, médian 5 et 4 ; tests_biais.scenarios.info_moins20 / anc_plus20: minimum 146 et 147 rangs changés (61,6 %)

Incertitude : Les tests de sensibilité font varier chaque pilier de ±20 % un par un, sans mesurer des variations combinées ou des changements de seuils internes aux critères.

### B-7 · Écarts structurels majeurs favorisant les réseaux, les gros volumes d'avis et les sites avec estimation en ligne

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

La méthode applique les mêmes règles à toutes les agences mais produit des écarts de moyenne très marqués : +18,87 points entre le tiers supérieur et le tiers inférieur en volume d'avis (amplifié par le critère de volume et le lissage vers 4,47), +9,66 points pour les agences de réseau par rapport aux indépendantes (surtout sur Informations +26,3 pts et Avis +12,1 pts), et +10,21 points pour les agences proposant une estimation en ligne (bien que ce critère soit non noté en v6, il est fortement corrélé aux piliers Honoraires et Informations).

Preuves : tests_biais.groups.reseau (n=46, note=70.49, info=77.1, avis=77.5) vs independante (n=191, note=60.83, info=50.8, avis=65.4) : écart +9,66 pts ; tests_biais.groups.grand_volume_avis (n=79, note=71.88, avis=80.1, serv=73.4) vs petit_volume_avis (n=79, note=53.01, avis=53.9, serv=51.2) : écart +18,87 pts ; tests_biais.groups.estimation_en_ligne (n=160, note=66.02, hono=67.3, info=62.4) vs sans_estimation_en_ligne (n=77, note=55.81, hono=44.1, info=42.5) : écart +10,21 pts

Incertitude : Ces écarts peuvent refléter en partie une meilleure conformité réglementaire et une plus grande maturité numérique des réseaux ou grandes agences, et pas uniquement un biais de formule ; l'absence d'accès aux données individuelles empêche d'isoler chaque facteur.

### B-8 · Vérification lacunaire au registre officiel (35,8 % d'échecs ou SIREN absents) et valeur neutre 50 attribuée à 37 agences

Catégorie : anciennete · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Plus d'un tiers (24/67) des agences de l'échantillon de contrôle d'ancienneté n'ont pas pu être recoupées avec l'API des entreprises (18 erreurs HTTP et 6 SIREN non publiés). Par ailleurs, 15,6 % des agences classées (37/237, incluant plusieurs enseignes connues comme ERA, L'Adresse, Barnes ou Stéphane Plaza) n'ont pas de date relevée et reçoivent arbitrairement 50/100 en ancienneté.

Preuves : registre_entreprises.counts: conforme=43, registre_injoignable=18 (26,9 %, HTTPError), siren_non_publie=6 (9,0 %) sur 67 agences contrôlées ; controles[V-10d]: 37 agences sur 237 (15,6 %) sans date de création relevée, recevant la valeur neutre 50 (équivalent à 10 ans d'ancienneté)

Incertitude : Les 18 erreurs HTTPError viennent d'une indisponibilité technique de l'API publique lors de la collecte d'audit et ne signifient pas que les dates publiées sont fausses ; en revanche, pour les 37 agences V-10d, la valeur 50 avantage les structures de moins de 10 ans et pénalise celles de plus de 10 ans.

### B-9 · Incohérences sur 22 avis partagés entre agences et non-vérifiabilité du dédoublonnage

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Le contrôle V-7 relève 22 divergences concernant le nombre de fiches portant un avis déclaré partagé chez 9 agences (notamment des groupes Orpi, Century 21 et ERA). Comme les textes des avis ne sont pas publiés dans les exports, ni les doublons entre plateformes (V-6) ni la légitimité de ces partages (V-7) ne peuvent être vérifiés de façon indépendante.

Preuves : controles[V-7]: severity=mineur, count=22 avis déclarés partagés entre k agences mais présents sur un autre nombre de fiches dans l'export, sur 9 agences ; controles[V-6]: non vérifiable à partir des exports (textes non publiés) ; resultats_deterministes.statuts: donnees_primaires=non_verifiees, dedoublonnage=non_verifie

Incertitude : L'écart de V-7 peut provenir d'avis filtrés ou de seuils de détection sur les 120 premiers caractères (règle I-13) non reproductibles sans les textes bruts.

### B-10 · Imputation d'ancienneté par SIREN partagé (47 agences) sans prise en compte de la date de lancement d'enseigne

Catégorie : anciennete · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Un cinquième des agences cannoises partage son SIREN avec au moins une autre agence classée (par exemple Orpi Mandelieu, AB Prestige et Presence sous un SIREN de 1990, ou Agence Mayent et My Agent sous un SIREN de 2013). Faute de date de lancement d'enseigne (0/237 dans V-10b), une nouvelle enseigne ou succursale exploitée par une société ancienne obtient immédiatement l'ancienneté de la société mère.

Preuves : controles[V-10]: 47 agences réparties dans 18 groupes de même SIREN (19,8 % du classement), dont 6 agences sous SIREN 378591689 (1990-06-15) et 4 sous SIREN 309346104 (1977-01-01) et 834407785 ; controles[V-10b]: date de lancement d'enseigne relevée pour 0 agence sur 237 ; registre_entreprises.limite: le registre donne la date de création de la société, pas celle de l'enseigne

Incertitude : L'absence de données sur la création de chaque établissement ou enseigne commerciale empêche de quantifier combien d'agences sous un SIREN ancien ont ouvert récemment.

### B-11 · Cinq barèmes d'honoraires impossibles à juger dans l'échantillon de relecture

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Pour trois agences, la relecture n'a extrait aucun contenu exploitable (page dynamique ou PDF sans couche texte), rendant impossible la vérification de 179 points (Iconique), 131 points (ND Immobilier) et 0 point (Home Clefs Av. Francis Tonner). Pour deux autres (Lamy, Riviera Immo), seule la page d'accueil tronquée a été archivée (0 point confirmé sur la portion visible, mais impossible à certifier pour l'ensemble du site).

Preuves : baremes_relus[home-clefs-properties-av-francis-tonner]: 0/179, url=https://estimation06.fr/, bytes=1235, status=contenu_insuffisant (page dynamique ? ) ; baremes_relus[iconique-agency-agence-immobiliere-a-cannes]: 179/179, url=honoraires.pdf, bytes=29241, status=contenu_insuffisant (page dynamique ? ) ; baremes_relus[nd-immobilier]: 131/179, url=65958902080b1fe7e80a1775-bareme.pdf, bytes=23829, status=contenu_insuffisant (page dynamique ? ) ; baremes_relus[agence-immobiliere-lamy-bd-de-lorraine] et [riviera-immo]: 0/179, page=site, text_truncated=true

Incertitude : Les PDF d'Iconique Agency et ND Immobilier peuvent être des PDF scannés/image contenant bien les barèmes notés ; de même Lamy ou Riviera Immo pourraient avoir un lien barème dans la partie tronquée ou sur une autre URL.

### B-12 · Confirmation intégrale des points d'honoraires publiés pour six agences de l'échantillon

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Pour six des vingt agences de baremes_relus, tous les points publiés pour les quatre critères d'honoraires (barème publié, montants TTC, payeur indiqué, barème complet) sont exactement conformes au texte intégral archivé. Ce constat confirme la fiabilité de la grille lorsque l'outil pointe sur le bon document lisible.

Preuves : baremes_relus[agence-immobiliere-laforet-cannes]: 67/30/48/34 (179/179) tous confirmés (PDF complet TTC, charge vendeur sauf mandat contraire, 0-125k€ et >125k€)  ; baremes_relus[caron-immobilier-transaction-location-viager]: 67/30/48/34 confirmés (PDF TTC, charge vendeur ou acquéreur, taux par type de mandat)  ; baremes_relus[villa-francia-immobilier-cannes]: 67/30/48/34 confirmés (PDF TVA 20% incluse, VENDEUR/ACQUEREUR explicites, toutes tranches <=75k à >1M€)  ; baremes_relus[baudoin-immobilier]: 67/30/0/34 confirmés (PDF 2024 TTC complet, payeur non indiqué pour la vente)  ; baremes_relus[baxton-immobilier-cannes-alsace]: 67/0/0/0 confirmés (seulement >50 000 € à 5,66 %, sans mention TTC ni payeur vente)  ; baremes_relus[postillon-immobilier-copropriete-le-beatrice]: 0/0/0/0 confirmés sur la page /en/legals/fees vide

Incertitude : Pour postillon-immobilier, la confirmation porte sur la page /en/legals/fees archivée ; une version française non collectée pourrait exister.

### B-13 · Règles opérationnelles importantes absentes ou insuffisamment précisées dans le texte public

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Plusieurs paramètres déterminants du calcul ne figurent pas dans la documentation publique : la pondération fixe à 0,5 (équivalent d'un avis de 3 ans) pour les plateformes dont les avis ne sont pas relevés un par un (I-1), les seuils exacts de reconnaissance des doublons et avis partagés (I-13), le traitement des avis négatifs Google dont la réponse n'a pas été relevée (I-8), ou encore la formule précise des piliers v6 (I-14).

Preuves : regles_appliquees_absentes_ou_contraires_au_texte: I-1 (plateformes non relevées en entier comptées par note globale avec poids fixe 0,5), I-2 (calcul exact de la moyenne de Nice sur agregats-plateformes.csv), I-8 (périmètre et traitement des réponses Google aux avis négatifs), I-10 (jour ignoré et juin par défaut pour l'ancienneté), I-13 (seuils de 5 mots, 70%/90% mots communs, 45 jours pour doublons et 120 caractères pour avis partagés)

Incertitude : L'impact chiffré spécifique de I-1, I-2, I-8, I-10 et I-13 sur les rangs à Cannes n'est pas fourni dans effet_des_regles_vs_texte_initial.

### B-14 · Absence de désavantage net global pour les sociétés récentes (moins de 10 ans) par rapport aux plus anciennes

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

Contrairement à l'hypothèse d'une pénalisation majeure des agences jeunes par le critère d'ancienneté, les 55 sociétés de moins de 10 ans obtiennent une note moyenne quasi identique à celle des 145 sociétés de 10 ans et plus (-0,78 point seulement). Leur retard attendu sur l'ancienneté (29,5 vs 88,6) est compensé par de meilleurs scores moyens en Avis (+2,3 pts) et en Service (+4,9 pts).

Preuves : tests_biais.groups.societe_moins_10_ans (n=55): note_moyenne=63.52, avis=69.1, serv=67.0, hono=63.3, conf=48.5, info=58.1, anc=29.5 ; tests_biais.groups.societe_10_ans_et_plus (n=145): note_moyenne=64.30, avis=66.8, serv=62.1, hono=64.0, conf=51.9, info=58.7, anc=88.6

Incertitude : Ce groupe exclut les 37 agences sans date relevée (V-10d) et peut inclure des sociétés juridiquement récentes créées lors de reprises d'agences déjà établies.

### B-15 · Absence de conflit d'intérêts direct à Cannes pour l'éditeur, mais dépendance à la moyenne niçoise de référence

Catégorie : conflit_interets · nature : fait_verifie · gravité : info · concerne l’éditeur : oui

Aucune des deux agences exploitées par SARL GESTION CASSINI n'étant classée à Cannes, le risque de favoritisme direct sur le classement cannois est nul. L'éditeur conserve néanmoins la maîtrise de la méthode v6 et le lissage bayésien des notes d'avis cannoises utilise une moyenne de référence issue de Nice (4,47) intégrant ses propres agences.

Preuves : classement.editeur=SARL GESTION CASSINI, agences_editeur=[gestion-cassini, immovendu] ; tests_biais.groups.editeur: n=0 ; voisines_editeur: n=0 ; agences_editeur: {} ; resultats_deterministes.recalcul.m_ref=4.47 et mandat (moyenne de Nice recalculée à partir des agences de Nice)

Incertitude : Les données niçoises servant à établir m_ref (4,47 le 29/11/2026 vs 4,453 cité dans I-2 au 15/11/2026) ne figurent pas dans le paquet de Cannes.

### B-16 · Reproduction déterministe intégrale des notes et des rangs publiés sur les 237 agences

Catégorie : calcul · nature : calcul_reproduit · gravité : info · concerne l’éditeur : non

Sur l'ensemble des 237 agences classées à Cannes, le recalcul indépendant reproduit sans aucune divergence ni cas limite d'arrondi la totalité des notes globales et des rangs publiés par le site.

Preuves : resultats_deterministes.statuts.calculs_reproduction=conforme ; resultats_deterministes.recalcul: examined=237, notes.conforme=237, notes.divergente=0, frontiere_arrondi=0, ranks_divergent=0, m_ref=4.47

Incertitude : La conformité du recalcul garantit l'exactitude arithmétique à partir des exports publiés par le site, mais ne valide pas la justesse des données primaires en amont ni le calcul externe de m_ref.

### B-17 · Écarts marginaux de comptage d'avis sur 2 plateformes et absence d'anomalies de suivi ou de journalisation

Catégorie : donnees · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Les volumes d'avis relevés un par un sont cohérents avec les totaux affichés pour 223 plateformes, avec seulement deux écarts minimes (1 et 2 avis sur Google). Aucune anomalie n'est signalée dans le journal des lectures (V-15) ni dans le suivi longitudinal des avis (V-13).

Preuves : controles[V-12a]: gardie-immobilier-s-g-i|google (24 relevés vs 22.0 déclarés) et century-21-azurim|google (136 relevés vs 137.0 déclarés), count=2 ; controles[V-12]: 0 anomalie > tolérance (10 % ou 2 avis) sur 223 plateformes relevées en entier ; controles[V-15a..e] et [V-13a..e]: count=0 partout

Incertitude : Les contrôles V-13* à 0 peuvent refléter l'absence de relevé antérieur comparable pour Cannes ou une stabilité complète entre deux relevés.

### B-18 · Conformité des dates d'ancienneté vérifiables avec le registre officiel

Catégorie : anciennete · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Pour l'ensemble des 43 agences de l'échantillon dont la requête au registre officiel a abouti, la date de création publiée par le site concorde au jour près avec celle du registre des entreprises, sans saisie manuelle ni exception déclarée.

Preuves : registre_entreprises.counts.conforme=43 sur 43 agences joignables avec SIREN publié (date_publiee === date_registre sur toutes les lignes conformes)  ; controles[V-10c]=0, [V-10e]=0, [V-10f]=0

Incertitude : Limité aux 43 agences dont le SIREN était publié et l'API joignable (les 24 autres lignes de registre_entreprises n'étant pas vérifiables).

## Points favorables au classement

- Reproduction déterministe parfaite des 237 notes et 237 rangs publiés (0 divergence de note, 0 divergence de rang, 0 frontière d'arrondi).
- Absence d'agence exploitée par l'éditeur (SARL GESTION CASSINI) dans le classement de Cannes, supprimant le risque de conflit d'intérêts direct sur la ville.
- Conformité exacte de 100 % des 43 dates de création vérifiables avec le registre officiel des entreprises (aucune saisie manuelle ni exception, V-10c/e/f à 0).
- Cohérence du nombre d'avis relevés un par un sur 223 plateformes relevées en entier (V-12 à 0, seuls deux écarts de 1 à 2 avis dans V-12a) et journal des lectures sans manquement (V-15a..e à 0).
- Validation intégrale des points publiés sur les 4 critères d'honoraires pour 6 agences relues (Laforêt, Caron, Villa Francia, Baudoin, Baxton, Postillon).
- Absence de biais global défavorable aux sociétés récentes de moins de 10 ans (-0,78 point seulement par rapport aux sociétés de 10 ans et plus).

## Points défavorables au classement

- Erreurs critiques et majeures dans l'évaluation des barèmes d'honoraires : 179/179 et 131/179 attribués à nat-immo et alex-immobilier sur des pages vides, 20/100 'illisible' sur deux PDF pourtant lisibles (Marclé, Héracl'Immo), surévaluation de critères absents pour la vente (Mellone Gastaldi, Croix des Gardes / Estate 919), et erreurs d'entités ou de documents (valerie-tocanier-immobilier mandataire d'ERA CP ; PDF locatif britannique en £ pour home-clefs-properties).
- Dépendance extrême aux avis sans profil précisé (71,2 % des 11 366 avis comptés), dont l'exclusion déplacerait 97,5 % des agences (231/237, jusqu'à 122 rangs et 4 sorties du top 10), alors que 77,2 % des agences exercent aussi la location ou la gestion.
- Contradictions entre le code appliqué et la méthode publique (I-4, I-6, I-7, I-11) modifiant 184 notes et 24 rangs, accompagnées de plusieurs règles importantes non documentées (I-1, I-2, I-8, I-13).
- Forte instabilité des rangs face aux pondérations (61,6 % à 88,2 % de rangs modifiés pour ±20 % sur un pilier) et effet disproportionné de l'ancienneté (93,2 % des rangs changés sans ce pilier qui ne pèse pourtant que 3,8 %).
- Écarts structurels importants en faveur des grands volumes d'avis (+18,87 pts vs petits volumes), des réseaux (+9,66 pts vs indépendantes) et des sites avec estimation en ligne (+10,21 pts bien que le critère soit non noté).
- Vérification incomplète de l'ancienneté (35,8 % des 67 agences contrôlées non recoupées avec le registre, 37 agences à la valeur neutre 50, et 47 agences partageant 18 SIREN sans date de lancement d'enseigne) et impossibilité d'auditer les textes d'avis (V-6/V-7).

## Instructions suspectes repérées dans les données


## Limites

- Les données primaires (textes des avis, détail des réponses Google, pages complètes des critères de confidentialité et d'information hors barèmes) ne figurent pas dans le paquet, rendant impossibles la vérification du dédoublonnage (V-6), des avis partagés (V-7) et du tri réel des avis de location/gestion parmi les 8 098 avis non précisés.
- Le calcul de la moyenne de référence m_ref (4,47) repose sur les données de Nice, absentes de ce paquet d'audit.
- Dans registre_entreprises, 18 agences sur 67 (26,9 %) ont retourné une erreur HTTPError lors de l'interrogation de l'API publique et 6 (9,0 %) n'avaient pas de SIREN publié ; aucune date d'ancienneté d'enseigne (V-10b) n'est disponible.
- Dans baremes_relus, l'audit des honoraires ne porte que sur un échantillon tiré de 20 agences, dont 3 ont un contenu insuffisant (PDF non extrait ou page dynamique), 2 sont des pages d'accueil tronquées et 4 pointent vers des URL anglaises /en/legals/fees pouvant différer des pages françaises utilisées lors de la collecte initiale.
- Les groupes comparatifs dans tests_biais (réseaux, volume, estimation en ligne) ne permettent pas de dissocier la part due aux biais méthodologiques de celle liée aux différences réelles de pratiques ou de qualité entre agences.
