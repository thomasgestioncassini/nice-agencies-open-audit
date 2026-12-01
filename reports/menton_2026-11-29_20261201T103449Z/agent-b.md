# Analyse initiale — IA B

Fournisseur : google · modèle : gemini-4-hydrogen · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : ae5046f55591cc0f261bc037eae0d498727b5eff8f8d4ea3d91ad45f1fc0564f
Coût : 0.2515 $ (36009 jetons lus, 26333 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

L'audit indépendant du classement des 92 agences immobilières de Menton (relevé du 29/11/2026, méthode v6) confirme la reproductibilité mathématique intégrale des scores publiés (92/92 notes conformes, 0 divergence de rang) et l'absence de l'éditeur SARL GESTION CASSINI dans le classement local. Toutefois, l'analyse met en évidence trois faiblesses majeures : 75,5 % des avis comptés ne précisent pas le profil de transaction (leur retrait modifierait 85 rangs sur 92 jusqu'à 42 places) ; la relecture des barèmes d'honoraires révèle des erreurs de classification pénalisantes sur des PDF pourtant lisibles (immotop et immobiltrend-group-real-estate notés 20/100, olmeta-immobilier privé de 30 points TTC) ainsi que 8 barèmes impossibles à vérifier sur les textes extraits (dont des URL anglaises sans grille tarifaire) ; enfin, le classement présente une forte sensibilité aux choix de pondération (supprimer l'ancienneté, qui pèse 3,8 %, déplace 78 agences sur 92) et des écarts importants en faveur des réseaux (+16,93 points), des agences à fort volume d'avis (+21,59 points) et de celles équipées d'outils numériques (+14,73 points).

## Constats

### B-1 · Poids massif des avis sans profil précisé et impact critique sur le classement

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Trois quarts (75,5 %) des 4 493 avis utilisés dans le calcul de transaction n'ont pas de profil d'auteur précisé mais sont intégralement retenus. Le test contrefactuel montrant qu'exclure ces avis modifie 85 rangs sur 92 (jusqu'à 42 places d'écart et 2 sorties/entrées dans le top 10) prouve que le classement repose principalement sur des avis dont la pertinence transactionnelle (vente ou achat) n'est pas vérifiée.

Preuves : tests_biais.avis_non_precises.avis_non_precises = 3390 ; tests_biais.avis_non_precises.avis_comptes = 4493 ; tests_biais.avis_non_precises.part_dans_les_avis_comptes = 0.755 ; tests_biais.avis_non_precises.exclus_faute_de_profil = 0 ; tests_biais.avis_non_precises.scenario_sans_non_precises.rangs_changes = 85 ; tests_biais.avis_non_precises.scenario_sans_non_precises.deplacement_max = 42 ; tests_biais.avis_non_precises.scenario_sans_non_precises.deplacement_median = 8 ; tests_biais.avis_non_precises.scenario_sans_non_precises.top10_inchanges = 8

Incertitude : Le paquet ne permet pas de connaître la part réelle d'avis de location, gestion ou syndic parmi les 3 390 avis non précisés, ni la répartition agence par agence.

### B-2 · Barèmes PDF parfaitement lisibles notés à tort comme illisibles (20/100) pour immotop et immobiltrend-group-real-estate

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Ces deux agences ont reçu la note forfaitaire de 20/100 pour barème prétendument illisible par l'outil du site. Or le texte de leurs PDF est intégralement extrait et lisible. D'après son texte, immotop remplit les 4 critères d'honoraires (barème publié 67/67, TTC 30/30, payeur indiqué 48/48, tranches complètes 34/34, soit 100/100 au lieu de 20/100, un manque à gagner de 14,32 points sur la note globale au poids de 17,9 %). Pour immobiltrend-group-real-estate, le barème publié (67/67), le caractère TTC (30/30) et la couverture des tranches dès 1 € (34/34) sont confirmés, seul le payeur vente manquant (0/48), soit une perte de plus de 53 points sur 100 sur ce pilier.

Preuves : baremes_relus[agence=immotop].status = lu ; baremes_relus[agence=immotop].points_publies = 20/100 (valeur fixe illisible) ; baremes_relus[agence=immotop].texte_page : 'Taux d'honoraires TTC** par tranche', 'Jusqu'à 99 999 € 6,00 %', 'De 100 000 € à 399 999 € 5,50 %', 'A partir de 400 000 € 5,25 %', 'à la charge du vendeur' ; baremes_relus[agence=immobiltrend-group-real-estate].status = lu ; baremes_relus[agence=immobiltrend-group-real-estate].points_publies = 20/100 (valeur fixe illisible) ; baremes_relus[agence=immobiltrend-group-real-estate].texte_page : 'Commission TTC', 'Vente 1~80.000 € 5000 €', 'Vente ≥ 80 001 € 6,00 %', 'Ces prix s'entendent TVA comprise'

Incertitude : L'impact exact sur le rang final de ces deux agences n'est pas calculable sans leurs notes sur les autres piliers, absentes du paquet.

### B-3 · Contradiction sur le critère Montants TTC pour olmeta-immobilier-expert-syndic-roquebrune-cap-martin

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le barème PDF d'olmeta-immobilier mentionne explicitement dès son en-tête que tous les prix sont TTC au taux de TVA actuel de 20 %. Le score de 0/30 attribué sur le critère 'Montants TTC' est donc contredit par le texte du document (tandis que 67/67, 0/48 faute de payeur en vente, et 34/34 pour les tranches de <20 000 € à >2 000 001 € sont confirmés).

Preuves : baremes_relus[agence=olmeta-immobilier-expert-syndic-roquebrune-cap-martin].points_publies : Montants TTC = 0/30, Barème publié = 67/67, Payeur = 0/48, Complet = 34/34 ; baremes_relus[agence=olmeta-immobilier-expert-syndic-roquebrune-cap-martin].texte_page : 'Nos honoraires Prix TTC au taux de TVA actuel de 20%'

Incertitude : L'extraction est postérieure de 10 jours à l'observation publiée (01/12/2026 vs 21/11/2026), mais le document porte la mention 'Barème applicable au 01/06/2021'.

### B-4 · Forte sensibilité du classement à la suppression du pilier ancienneté (78 rangs modifiés malgré un poids de 3,8 % )

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Bien que l'ancienneté ne pèse que 3,8 % de la note totale, sa neutralisation modifie 78 classements sur 92 (84,8 %). Cela s'explique par la faible dispersion des notes globales combinée à un écart massif de 61,1 points sur ce pilier entre les sociétés de moins de 10 ans (27,5) et celles de 10 ans et plus (88,6). Paradoxe notable : les agences récentes obtiennent de meilleurs scores moyens sur l'ensemble des autres piliers et une note globale moyenne supérieure (68,63 contre 65,62), mais sont pénalisées sur le classement ordinal par ce critère juridique.

Preuves : classement.methode.poids.anc = 3.8 ; tests_biais.scenarios.sans_anciennete.rangs_changes = 78 ; tests_biais.scenarios.sans_anciennete.deplacement_max = 7 ; tests_biais.scenarios.sans_anciennete.deplacement_median = 2.0 ; tests_biais.scenarios.sans_anciennete.top10_inchanges = 9 ; tests_biais.groups.societe_moins_10_ans : n=24, note_moyenne=68.63, anc=27.5, serv=79.2, avis=72.5 ; tests_biais.groups.societe_10_ans_et_plus : n=62, note_moyenne=65.62, anc=88.6, serv=64.2, avis=70.5

Incertitude : Les notes individuelles des agences récentes n'étant pas fournies, on ne peut pas identifier précisément quelles agences gagnent ou perdent des places dans le scénario sans ancienneté.

### B-5 · Écarts structurels importants en faveur des réseaux, des gros volumes d'avis et des sites équipés d'outils numériques

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

La méthode produit des écarts moyens très marqués entre catégories : +16,93 points pour les réseaux par rapport aux indépendantes (porté notamment par +36,2 points en honoraires et +27,4 en informations) ; +21,59 points entre le tiers à grand volume d'avis et le tiers à petit volume ; et +14,73 points pour les agences disposant d'un outil d'estimation en ligne par rapport à celles qui n'en ont pas (bien que ce critère soit officiellement exclu de la note en v6), reflétant la forte pénalisation des agences sans site web structuré sur les piliers web (honoraires et confidentialité).

Preuves : tests_biais.groups.reseau (n=11, note_moyenne=79.87, hono=90.9, info=81.6) vs independante (n=81, note_moyenne=62.94, hono=54.7, info=54.2) ; tests_biais.groups.grand_volume_avis (n=32, note_moyenne=74.36) vs volume_moyen (n=30, 67.14) vs petit_volume_avis (n=30, 52.77) ; tests_biais.groups.estimation_en_ligne (n=63, note_moyenne=69.61, hono=69.1, conf=55.5) vs sans_estimation_en_ligne (n=29, note_moyenne=54.88, hono=37.3, conf=34.7)

Incertitude : Les corrélations observées entre groupes ne permettent pas d'isoler la causalité propre à la méthode de la qualité intrinsèque des agences (par exemple un réseau dispose plus souvent de gabarits juridiques conformes).

### B-6 · Impossibilité de vérifier et contradictions apparentes sur les barèmes relus via des pages en anglais sans grille tarifaire

Catégorie : honoraires · nature : non_verifiable · gravité : majeur · concerne l’éditeur : non

Quatre pages HTML de barèmes ont été relues sur des URL anglophones (/en/...) ne contenant aucun montant tarifaire dans le texte extrait. Pour agence-europeenne et marchetti-menton, les points détaillés publiés le 21/11/2026 (respectivement 131/179 et 179/179) sont impossibles à confirmer et formellement contredits par le texte extrait. Pour agence-centrale-transaction et nicevista-estate (notés 20/100), l'absence de texte tarifaire ne permet pas non plus de vérifier si un barème existe sur la version française ou sous forme d'image.

Preuves : baremes_relus[agence=agence-europeenne].url = https://agence-europeenne.com/en/our-fees ; points_publies = 67, 30, 0, 34 ; baremes_relus[agence=marchetti-menton].url = https://marchettimenton.com/en/legals/fees ; points_publies = 67, 30, 48, 34 ; texte_page = 'Download fees' ; baremes_relus[agence=agence-centrale-transaction].url = https://agencecentralementon.com/en/legals/fees ; points_publies = 20/100 ; baremes_relus[agence=nicevista-estate].url = https://nicevista.estate/en/legals/fees ; points_publies = 20/100

Incertitude : Les sites sous moteur Apimo peuvent afficher les tarifs sur la version française ou dans un document PDF lié ('Download fees' pour marchetti-menton) qui n'a pas été suivi lors de la relecture du 01/12/2026.

### B-7 · Règles appliquées contraires au texte public sur les arrondis (67 notes changées) et non documentées sur des paramètres clés

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le code appliqué contredit le texte méthodologique public sur la règle d'arrondi (I-7 : les piliers sont arrondis au dixième et la note finale au centième alors que le texte annonce un classement selon la note exacte), ce qui modifie 67 notes sur 92 et 2 rangs à Menton. Trois autres divergences (I-4 sur les doublons dans la régularité, I-6 sur la redistribution d'un sous-critère manquant, et I-11 sur le départage incluant tous les profils d'avis) ont un effet nul à Menton. En outre, des règles structurantes restent non documentées dans le texte public (poids fixe 0,5 pour plateformes non relevées I-1, calcul exact de m_ref I-2, seuils de reconnaissance des doublons et avis partagés I-13).

Preuves : regles_appliquees_absentes_ou_contraires_au_texte.I-7 (contradiction arrondis) ; effet_des_regles_vs_texte_initial.I-7 : notes_changees=67, rangs_changes=2, deplacement_max=1 ; regles_appliquees_absentes_ou_contraires_au_texte.I-4 (contradiction doublons régularité) : 0 effet sur Menton ; regles_appliquees_absentes_ou_contraires_au_texte.I-6 (ambiguïté redistribution sous-critère) : 0 effet sur Menton ; regles_appliquees_absentes_ou_contraires_au_texte.I-1, I-2, I-8, I-10, I-11, I-13

Incertitude : L'effet de I-1, I-2, I-8, I-10 et I-13 n'est pas chiffré dans effet_des_regles_vs_texte_initial.

### B-8 · Incohérence de notation du critère 'Barème complet' entre azur-patrimoine-immobilier et azur-metropole-immobilier

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

azur-patrimoine-immobilier obtient 34/34 pour un barème complet alors que ses tranches s'arrêtent à 20 000 000 € en habitation/terrains et à 2 000 000 € en commercial (et commencent à 1 000 €), tandis qu'azur-metropole-immobilier reçoit 0/34 avec des tranches bornées à 2 000 000 € en habitation. Cette différence de traitement sur des bornes finies révèle un manque d'homogénéité dans l'application du critère.

Preuves : baremes_relus[agence=azur-patrimoine-immobilier].points_publies : Complet = 34/34 ; texte_page : '1 000 € - 23 000 € ... 100 001 € - 20 000 000 €', commercial '1 000 € - 2 000 000 €' ; baremes_relus[agence=azur-metropole-immobilier].points_publies : Complet = 0/34 ; texte_page : '60 000 € ... 300 001 € - 2 000 000 €'

Incertitude : Les règles exactes de seuil haut (2 M€ vs 20 M€) utilisées par l'extracteur du site ne sont pas documentées.

### B-9 · Traitement hétérogène et vérification impossible pour les documents illisibles (i-d-m-properties, immocenter, cerutti, hemma-immobilier) 

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Quatre agences ne peuvent être jugées d'après les textes extraits : hemma-immobilier renvoie une erreur HTTP lors de la relecture ; cerutti-gestion-immobiliere n'affiche que des menus sans tarif ; immocenter et i-d-m-properties sont des PDF de contenu insuffisant (probablement scannés). On note en outre une incohérence entre immocenter (noté au forfait 20/100) et i-d-m-properties (noté 97/179 sur des critères détaillés malgré un PDF non extractible par l'outil de relecture).

Preuves : baremes_relus[agence=i-d-m-properties-transaction-gestion] : status='contenu_insuffisant (page dynamique ?)', points_publies = 67, 30, 0, 0 ; baremes_relus[agence=immocenter] : status='contenu_insuffisant (page dynamique ?)', points_publies = 20/100 ; baremes_relus[agence=cerutti-gestion-immobiliere] : status='lu' (aucun tarif dans le texte), points_publies = 20/100 ; baremes_relus[agence=hemma-immobilier] : status='echec' (HTTPError), points_publies = 20/100

Incertitude : Ces documents peuvent contenir des images ou tableaux PDF scannés lisibles humainement ou par OCR lors de la collecte du 21-22/11/2026.

### B-10 · Partage de SIREN par 23 agences (25 % du classement) et impossibilité de distinguer l'âge de l'enseigne de celui de la société

Catégorie : anciennete · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Dix sociétés juridiques exploitent chacune 2 ou 3 fiches classées séparément (23 agences sur 92), toutes recevant la date de création du SIREN commun. Faute de relevé de la date de lancement d'enseigne pour les agences de Menton (0/92 au contrôle V-10b), une enseigne ou filiale commerciale récemment créée mais portée par une société ancienne (comme une franchise ou seconde marque sur un SIREN de 1979 ou 1990) bénéficie automatiquement de l'ancienneté maximale de la structure mère.

Preuves : resultats_deterministes.controles[code=V-10].count = 10 groupes (23 agences) ; resultats_deterministes.controles[code=V-10b].count = 0 sur 92 ; registre_entreprises.limite : 'le registre donne la date de création de la société, pas celle de l'enseigne'

Incertitude : La date réelle d'ouverture ou de changement d'enseigne de chaque établissement secondaire est inconnue pour les 92 agences.

### B-11 · Indisponibilité du registre des entreprises pour près d'un tiers de l'échantillon vérifié (14 sur 43 en HTTPError )

Catégorie : donnees · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Sur les 43 agences testées auprès de l'API officielle des entreprises, 14 (32,6 %) ont échoué sur une erreur HTTP, laissant 10 SIREN distincts non vérifiés de manière indépendante dans cet audit.

Preuves : registre_entreprises.counts : conforme=29, registre_injoignable=14

Incertitude : Pour 4 agences de cette liste partageant un SIREN vérifié via une autre entité conforme du même groupe (century-21-moliere-menton, laforet-menton, l-so-immobilier-cote-dazur, et agence-les-palmiers/cap-brune via top-loisirs), la date de création du SIREN est indirectement corroborée.

### B-12 · Effet de la valeur neutre (50) pour 6 agences sans date de création face à une moyenne locale de 70,1

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Six agences (6,5 % du classement) dont la date de création n'a pas été relevée reçoivent la valeur fixe de 50 (équivalant à 10 ans d'existence). Cette règle désavantage les éventuelles agences anciennes par rapport à la moyenne de la ville (70,1) et avantage au contraire les sociétés créées depuis moins de 10 ans (moyenne 27,5) dont le SIREN n'a pas été retrouvé.

Preuves : resultats_deterministes.controles[code=V-10d].count = 6 ; tests_biais.groups.toutes.anc = 70.1 ; tests_biais.groups.societe_10_ans_et_plus.anc = 88.6 ; tests_biais.groups.societe_moins_10_ans.anc = 27.5

Incertitude : L'ancienneté réelle de ces 6 entités et l'impact exact sur leur rang ne sont pas connus.

### B-13 · Anomalie mineure sur le décompte des avis partagés (V-7) pour deux agences

Catégorie : donnees · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Trois avis déclarés partagés entre k agences apparaissent sur un nombre différent de fiches dans l'export pour immobiltrend-group-real-estate et limandat-real-estate-cap-martin.

Preuves : resultats_deterministes.controles[code=V-7].severity = mineur, count = 3

Incertitude : Les textes complets des avis n'étant pas publiés dans les exports, il est impossible de vérifier si le partage détecté provient d'avis identiques légitimes (groupe/mandat partagé) ou d'un artefact de correspondance sur 120 caractères.

### B-14 · Instabilité ordinale généralisée sous perturbation modérée des pondérations (±20 % )

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

Chaque variation de ±20 % du poids d'un seul pilier déplace entre 24 et 59 agences sur 92, avec des sauts atteignant 7 rangs pour les honoraires et 6 rangs pour les avis. Les positions intermédiaires du classement sont donc fortement dépendantes de l'arbitrage subjectif des poids.

Preuves : tests_biais.scenarios : avis_plus20 (59 rangs changés, max 6), avis_moins20 (55, max 6), hono_moins20 (57, max 7), hono_plus20 (45, max 7), serv_moins20 (52, max 5), serv_plus20 (51, max 4), conf_moins20 (45, max 3), conf_plus20 (44, max 3), anc_plus20 (39, max 3), info_plus20 (29, max 2)

Incertitude : Aucune donnée sur la distribution précise des écarts de score entre rangs consécutifs.

### B-15 · Absence de l'éditeur à Menton mais persistance d'un lien méthodologique via la moyenne de référence de Nice

Catégorie : conflit_interets · nature : fait_verifie · gravité : info · concerne l’éditeur : oui

L'éditeur SARL GESTION CASSINI ne classe aucune de ses deux agences à Menton, écartant tout conflit d'intérêts direct de positionnement local. Il demeure néanmoins acteur immobilier régional utilisant une moyenne de référence externe issue de Nice (4,47 au 29/11/2026, différente de la valeur illustrative 4,453 datée du 15/11/2026 dans I-2) pour lisser les notes d'avis de Menton.

Preuves : classement.editeur = SARL GESTION CASSINI ; classement.agences_editeur = [gestion-cassini, immovendu] ; tests_biais.groups.editeur.n = 0 ; resultats_deterministes.recalcul.m_ref = 4.47 ; regles_appliquees_absentes_ou_contraires_au_texte.I-2 : '4,453 au 15/11/2026'

Incertitude : Le paquet ne permet pas de vérifier si la moyenne de Nice (4,47) est manipulée ou biaise différemment Menton par rapport à un lissage sur la moyenne locale de Menton.

### B-16 · Reproduction exacte des 92 notes globales et rangs publiés par le recalcul déterministe

Catégorie : calcul · nature : calcul_reproduit · gravité : info · concerne l’éditeur : non

Les scores et rangs des 92 agences de Menton sont intégralement conformes aux règles implémentées dans les scripts du site.

Preuves : resultats_deterministes.statuts.calculs_reproduction = conforme ; resultats_deterministes.recalcul : examined=92, conforme=92, divergente=0, frontiere_arrondi=0, ranks_divergent=0

Incertitude : Le recalcul reproduit les formules du code à partir des données du site ; il ne valide pas la justesse des données primaires collectées sur le web.

### B-17 · Confirmation complète des points d'honoraires publiés pour 8 des 20 barèmes relus

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Pour ces 8 agences, chaque note critère par critère attribuée par le site est entièrement confirmée par le texte des barèmes extraits, y compris la détection fine d'imperfections (absence de payeur en vente sur 4 agences, trou tarifaire entre 99 000 € et 100 000 € chez immobilia-re, ou plafonnement à 1 M€ chez sunrise et 2 M€ chez azur-metropole).

Preuves : baremes_relus : amarante (67/30/0/34), azur-metropole (67/0/0/0, tranches s'arrêtant à 2M€), bioves (67/0/0/34), fci-menton (67/30/0/34), immobilia-re (67/30/48/0, trou entre 99k€ et 100k€), limandat (67/30/48/34), sunrise (67/0/48/0, tranches s'arrêtant à 1M€), testa (67/30/48/34)

Incertitude : La confirmation porte sur la cohérence entre le texte relu le 01/12/2026 et les observations du 21-22/11/2026.

### B-18 · Conformité totale des 29 dates de création d'entreprises vérifiables dans le registre public

Catégorie : anciennete · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Pour les 29 agences dont l'interrogation de l'API officielle recherche-entreprises a abouti, la date de création publiée par le classement correspond au jour près à la date officielle du registre, sans saisie manuelle ni exception déclarée.

Preuves : registre_entreprises.counts.conforme = 29 ; resultats_deterministes.controles[code=V-10c, V-10e, V-10f].count = 0

Incertitude : 14 agences de l'échantillon n'ont pas pu être vérifiées (HTTPError) et 49 autres agences de la ville ne figuraient pas dans l'échantillon vérifié.

### B-19 · Absence d'anomalie sur les contrôles de complétude des plateformes, de journal des lectures et de traçabilité du tirage

Catégorie : donnees · nature : fait_verifie · gravité : info · concerne l’éditeur : non

L'ensemble des contrôles automatiques portant sur le nombre d'avis relevés par plateforme (91 plateformes relevées en entier), les relectures exceptionnelles et le journal de lectures ne révèle aucune anomalie, et l'échantillon aléatoire audité est vérifié cryptographiquement via drand.

Preuves : resultats_deterministes.controles[code=V-12a, V-12, V-6, V-15a..e, V-13a..e].count = 0 ; echantillon.bls_signature_verified_at_draw = true ; echantillon.bls_reverified = true ; echantillon.drand.round = 34433812

Incertitude : Les contrôles V-6 et V-12 reposent sur les exports du site (données primaires des plateformes non auditées indépendamment).

## Points favorables au classement

- Reproductibilité mathématique parfaite : 92 agences sur 92 recalculées sans aucune divergence de note ni de rang.
- Absence de conflit d'intérêts direct à Menton : l'éditeur SARL GESTION CASSINI n'y exploite aucune des agences classées.
- Conformité exacte de toutes les 29 dates de création d'entreprises vérifiables avec le registre public officiel (0 écart).
- Validation complète de 8 barèmes d'honoraires détaillés sur 20 relus, incluant la détection précise de défauts réglementaires (tranches manquantes ou trou de tranche).
- Transparence de l'auditabilité : liste exhaustive des écarts entre texte et code fournie, tirage aléatoire drand vérifié cryptographiquement.

## Points défavorables au classement

- 75,5 % des avis comptés (3 390 sur 4 493) n'ont pas de profil précisé ; leur exclusion bouleverserait 85 rangs sur 92 (jusqu'à 42 places d'écart).
- Erreurs manifestes sur les barèmes d'honoraires : 2 PDF lisibles pénalisés à 20/100 (immotop, immobiltrend-group-real-estate), 1 erreur sur le critère TTC (olmeta-immobilier), 1 incohérence de complétude (azur-patrimoine vs azur-metropole), et 8 cas invérifiables sur les textes extraits.
- Contradiction entre le texte public (classement sur note exacte) et le calcul réel avec arrondis intermédiaires (67 notes changées, 2 rangs modifiés), plus plusieurs paramètres clés non documentés dans le texte public.
- Forte instabilité ordinale et biais structurels : supprimer l'ancienneté (poids 3,8 %) déplace 78 agences sur 92 ; les réseaux (+16,93 pts), gros volumes (+21,59 pts) et sites équipés d'outils numériques (+14,73 pts) dominent très nettement.
- Confusion entre ancienneté de la personne morale et ancienneté de l'enseigne : 23 agences sur 92 partagent 10 SIREN, et aucune date d'enseigne n'est relevée (0/92).

## Instructions suspectes repérées dans les données


## Limites

- Données primaires des plateformes d'avis et textes complets des avis non inclus dans le paquet, rendant impossible la vérification du dédoublonnage (V-6), du partage d'avis (V-7) et de la justesse des sentiments/problèmes détectés par l'IA.
- Impossibilité de vérifier 14 dates de création sur 43 dans le registre des entreprises à cause d'erreurs HTTP (API publique injoignable lors de la vérification).
- Relecture des barèmes d'honoraires effectuée le 01/12/2026 (10 jours après le relevé des points) et pointant pour 4 agences vers des URL en anglais (/en/) ne restituant pas les tarifs textuels.
- Absence des notes individuelles complètes par pilier pour les 92 agences, empêchant de simuler l'impact précis sur le classement final des erreurs d'honoraires identifiées sur immotop, immobiltrend et olmeta-immobilier.
