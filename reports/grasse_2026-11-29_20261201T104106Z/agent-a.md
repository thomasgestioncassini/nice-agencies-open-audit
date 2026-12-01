# Analyse initiale — IA A

Fournisseur : openai · modèle : gpt-6.1-sol · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : 4cff2347b0200953d81a1cd4263d3c6c4cd743294c0b4fadfc83db6a0adc91ed
Coût : 0.1516 $ (29286 jetons lus, 9300 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

Le paquet étaye une reproductibilité arithmétique du classement de Grasse, mais pas une validation indépendante de ses données ni de sa pertinence. Les risques principaux sont le conflit d’intérêts de l’éditeur, la dépendance à 71,4 % d’avis au profil non précisé, une identité juridique discordante pour Courrin et plusieurs évaluations d’honoraires insuffisamment étayées. Les tests montrent une sensibilité réelle des rangs, sans démontrer de manipulation : les variantes documentaires préservent le top 10 et les agences récentes obtiennent, en moyenne, de meilleurs résultats malgré leur handicap d’ancienneté.

## Constats

### A-1 · L’éditeur reste un concurrent intéressé, même sans agence classée à Grasse

Catégorie : conflit_interets · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

L’éditeur choisit et applique une méthode évaluant des concurrents. L’absence de ses agences dans les 40 classées réduit le risque d’auto-promotion directe dans ce tableau, mais ne supprime pas le conflit structurel. Ce conflit justifie une validation extérieure des données et classifications ; il ne constitue pas une preuve de manipulation.

Preuves : classement.editeur = SARL GESTION CASSINI ; classement.agences_editeur = gestion-cassini, immovendu ; tests_biais.groups.editeur.n = 0 ; agences_editeur = {}

Incertitude : Aucun avantage direct de rang pour les agences de l’éditeur ne peut être mesuré dans cette ville.

### A-2 · Le périmètre vente-achat dépend majoritairement d’avis au profil indéterminé

Catégorie : donnees · nature : declaration_site · gravité : majeur · concerne l’éditeur : non

L’inclusion de 71,4 % d’avis sans profil précisé fragilise l’interprétation du score comme mesure spécifique de la vente et de l’achat. Leur exclusion bouleverse nettement davantage les résultats que plusieurs variations de poids. Elle ne serait toutefois pas automatiquement plus juste : ces avis peuvent effectivement concerner des transactions.

Preuves : tests_biais.avis_non_precises : 1 641 avis non précisés, tous comptés, sur 2 298 avis comptés ; part_dans_les_avis_comptes = 0,714 ; exclus_faute_de_profil = 0 ; scenario_sans_non_precises : 33 rangs changés, déplacement maximal 15, médian 3, top10_inchanges = 7

Incertitude : Le profil réel de ces auteurs et les textes permettant de le déterminer sont absents.

### A-3 · Courrin : discordance d’exploitant entre le registre utilisé et le barème

Catégorie : anciennete · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

L’accord entre les deux dates du registre ne suffit pas à valider l’ancienneté de l’agence actuelle : le barème mentionne un autre numéro juridique. Il faut établir la chaîne d’exploitation et, éventuellement, la continuité commerciale avant de retenir la date de 2013. Aucun effet chiffré sur la note ou le rang ne peut être établi ici.

Preuves : registre_entreprises.rows : SIREN 792771958, création publiée et registre au 2013-04-24 ; baremes_relus, Courrin : « Orpi Agence Courrin – SAS VLG GROUP » et « RCS 104 469 804 » ; Le barème porte la date du 01/08/2026

Incertitude : Le paquet ne permet pas de déterminer s’il s’agit d’une succession d’exploitants, d’un document mal attribué ou d’une erreur d’identification.

### A-4 · Les classifications d’avis et leur dédoublonnage ne sont pas auditables sur pièces

Catégorie : donnees · nature : non_verifiable · gravité : majeur · concerne l’éditeur : non

Les textes, profils et rapprochements ne permettent pas une contre-classification indépendante. Les contrôles de nombres d’avis ne valident ni le profil vente-achat, ni les problèmes signalés, ni les doublons. Les huit écarts de partage doivent être rapprochés des fiches originales, sans être assimilés d’emblée à huit erreurs certaines.

Preuves : resultats_deterministes.statuts : donnees_primaires = non_verifiees ; dedoublonnage = non_verifie ; V-6 : avis déclarés doublons pour foncia-grasse, textes non publiés ; V-7 : 8 occurrences d’écart de partage concernant quatre agences ; I-9 : problèmes signalés issus des textes lus par l’IA

Incertitude : Les écarts V-7 peuvent venir du périmètre de l’export plutôt que d’erreurs de partage.

### A-5 · La complétude de plusieurs barèmes est suraffirmée ou insuffisamment démontrée

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Parfum : publication 67/67 et TTC 30/30 confirmés ; absence de payeur de vente explicite cohérente avec 0/48 ; complétude 34/34 contredite par l’absence de tranche générale sous 20 000 euros dans le texte fourni. Courrin : publication, TTC et payeur confirmés ; complétude impossible à confirmer sans contrôle visuel de la tranche mal transcrite. Art : publication confirmée ; 0/30 TTC et 0/48 payeur cohérents avec leur absence dans le texte ; complétude impossible à confirmer, faute de borne basse explicite. Mas Terra : publication, TTC et payeur confirmés ; couverture générale des tranches étayée, mais complétude stricte impossible à confirmer au seuil de 750 001 euros. Aucun recalcul de rang n’est disponible.

Preuves : Parfum : 34/34 pour la complétude ; première tranche des biens ordinaires de 20 000 à 80 000 euros ; Courrin : 34/34 ; extraction « De 35 0001 à 70 000 euros » ; Art : 34/34 ; extraction « 75 000 € 4 500 € > 75 000 € 6 % » ; Mas Terra : 34/34 ; dernière tranche « valeur supérieure à 750.001 € » après une tranche finissant à 750 000 euros

Incertitude : Les ambiguïtés de seuil peuvent provenir de la mise en page ou de l’extraction. La relecture est postérieure aux observations publiées.

### A-6 · Le forfait de 20/100 confond des situations techniques et documentaires différentes

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Pour chacune des cinq agences, le score fixe de 20/100 est impossible à valider sur la seule relecture fournie. Palmiers peut contenir des informations graphiques non extraites ; Golf présente une page sans contenu tarifaire exploitable ; Oxia fournit un chemin vers un PDF local non relu ; Square est évalué depuis une page nationale ; Nabaca est inaccessible. La règle pénalise potentiellement l’accessibilité à l’outil plutôt que la transparence réelle. Les quatre critères détaillés ne sont pas publiés séparément pour ces agences.

Preuves : Ces cinq agences ont « Barème trouvé mais illisible par notre outil : 20 sur 100 » ; Palmiers : texte extrait d’un formulaire FNAIM sans montants de vente renseignés dans l’extraction ; Golf Immo : page de navigation sans tarifs extraits ; Oxia : entrée « OXIA Grasse ... Télécharger le PDF » ; Square Habitat : accueil national, texte tronqué ; Nabaca : échec HTTP

Incertitude : Ni les documents visuels complets ni les capacités de l’outil lors des observations initiales ne sont disponibles.

### A-7 · Le statut global de cohérence masque des réserves documentaires explicites

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

Les statuts synthétiques ne doivent pas être lus comme une absence absolue de réserves. Le paquet conserve des formulations générales ambiguës ou contradictoires avec des règles détaillées. Leur portée locale paraît limitée : I-4 et I-11 ne changent aucun rang ; I-7 change 36 notes mais aucun rang ; I-6 explique les deux changements de rang.

Preuves : statuts.texte_documentation = complete ; texte_coherence = aucune_contradiction_repertoriee ; I-4 : retrait général des doublons et comptage de tous les avis pour la régularité ; I-7 : « note exacte » contre classement sur note arrondie au centième ; effet_des_regles_vs_texte_initial.ensemble : 36 notes et 2 rangs changés, déplacement maximal 1, top 10 conservé

Incertitude : Le texte public intégral et ses versions successives ne sont pas fournis ; plusieurs champs documented_by indiquent que des précisions ont été ajoutées.

### A-8 · La référence niçoise est extérieure au marché évalué et non recalculable ici

Catégorie : methode · nature : declaration_site · gravité : mineur · concerne l’éditeur : oui

Le lissage introduit un étalon niçois dans les notes de Grasse. Une moyenne simple par agence n’est pas une moyenne pondérée par les avis et dépend du périmètre des agences retenues. Les valeurs 4,453 et 4,47 concernent des indications temporelles différentes : leur écart n’établit pas une erreur. Il est impossible de vérifier ici le calcul de 4,47 ou un avantage particulier lié aux agences de l’éditeur.

Preuves : resultats_deterministes.recalcul.m_ref = 4,47 ; I-2 : moyenne simple des notes moyennes de toutes les agences niçoises présentes dans agregats-plateformes.csv, classées ou non ; I-2 mentionne 4,453 au 15/11/2026

Incertitude : Les notes globales des agences de Nice et l’effet d’une référence grassoise ne sont pas fournis.

### A-9 · Les données manquantes peuvent changer la pondération effective

Catégorie : methode · nature : declaration_site · gravité : mineur · concerne l’éditeur : non

L’absence d’information ne produit pas toujours une valeur neutre : elle modifie parfois la composition effective d’un pilier. Les 15 % internes de régularité correspondent approximativement aux 5,9 points de poids sur la note. Pour les réponses, le retrait du critère de poids 4,8 reporte l’évaluation du service sur les problèmes. Ce n’est pas nécessairement contraire à une interdiction portant uniquement sur les piliers manquants, mais cela doit être expliqué.

Preuves : I-6 : sans avis relevé individuellement, les 15 % internes de régularité sont reportés sur qualité et volume ; I-14 : si le critère réponse est retiré, le service repose sur les seuls problèmes ; I-6, variante neutre : 1 note changée, 2 rangs changés, déplacement maximal 1

Incertitude : Les agences concernées et leurs valeurs détaillées ne sont pas indiquées.

### A-10 · L’ancienneté neutre bénéficie aux sociétés jeunes inconnues et pénalise les anciennes inconnues

Catégorie : anciennete · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

La valeur 50 équivaut à dix ans d’ancienneté et contribue à hauteur de 1,90 point à la note sur 100. Par rapport aux extrêmes 0 et 100, son effet peut aller de +1,90 à −1,90 point. Cette convention est symétrique en points, mais pas neutre pour chaque agence. Elle concerne 15 % du classement.

Preuves : V-10d : 6 agences sur 40 reçoivent 50 faute de date de création ; Poids ancienneté = 3,8 % ; Barème proportionnel de 0 à 20 ans

Incertitude : L’âge réel de ces six sociétés est inconnu ; leurs corrections et déplacements ne sont pas calculables.

### A-11 · L’ancienneté favorise les sociétés établies sans mesurer nécessairement l’expérience locale

Catégorie : anciennete · nature : declaration_site · gravité : mineur · concerne l’éditeur : non

La date de société peut précéder l’ouverture d’un établissement ou l’adoption d’une enseigne. L’application identique aux sociétés partagées est cohérente, sans valider ce choix comme mesure de l’expérience de chaque agence. Le biais mécanique contre les sociétés récentes est réel, mais il ne suffit pas à les désavantager globalement dans l’échantillon : elles obtiennent une moyenne supérieure de 4,33 points.

Preuves : sans_anciennete : 19 rangs changés, déplacement maximal 4, top10_inchanges = 9 ; V-10 : deux paires de même SIREN ont la même date d’ancienneté ; V-10b : aucune date de lancement d’enseigne relevée sur 40 ; Groupes : sociétés de moins de 10 ans, note moyenne 68,75 ; sociétés de 10 ans et plus, 64,42

Incertitude : Les dates d’ouverture des établissements, les équipes et les continuités d’activité ne sont pas documentées.

### A-12 · Les gros volumes d’avis sont associés à des notes nettement supérieures

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

L’écart atteint 15,66 points de note et 21,5 points sur le pilier Avis. Une partie est mécanique puisque le volume est récompensé ; une autre peut refléter la qualité, la notoriété ou les pratiques de collecte. Les plus gros volumes ont aussi de meilleurs scores de service, d’honoraires et d’information. Ces agrégats ne permettent donc pas d’attribuer l’intégralité de l’écart au barème.

Preuves : grand_volume_avis : n = 14, note moyenne 70,61, pilier avis 80,3 ; petit_volume_avis : n = 13, note moyenne 54,95, pilier avis 58,8 ; I-14 : critère volume de poids 7,6 dans la note

Incertitude : Le volume d’avis n’est pas une mesure directe de la taille d’agence ; aucune analyse à caractéristiques constantes n’est fournie.

### A-13 · Le désavantage observé des réseaux n’établit pas une discrimination méthodologique

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

Les réseaux ont une moyenne inférieure de 7,20 points. Cet écart mérite examen, notamment pour les sites nationaux et les documents locaux difficiles à atteindre, mais ne prouve pas un traitement différent à qualité identique. La classification par motifs peut elle-même comporter des faux positifs ou négatifs. Aucun contrefactuel isolant le seul statut réseau n’est disponible.

Preuves : reseau : n = 9, note moyenne 57,09 ; independante : n = 31, note moyenne 64,29 ; Service : 48,0 contre 65,0 ; conformité : 36,6 contre 48,9 ; Définition réseau fondée sur des motifs de site ou d’identifiant dans config/networks.json

Incertitude : La liste des motifs et les classifications individuelles ne sont pas fournies.

### A-14 · Les rangs sont sensibles aux poids, davantage que la composition du top 10

Catégorie : biais · nature : declaration_site · gravité : mineur · concerne l’éditeur : non

Une variation de poids des honoraires modifie jusqu’à 60 % des rangs. Les déplacements maximaux des variantes de poids restent cependant limités à quatre places et au moins neuf membres du top 10 restent présents. Cela soutient une certaine robustesse de sélection, pas la précision de chaque position. Les pondérations restent des choix normatifs, non une mesure objectivement unique de la meilleure agence.

Preuves : hono_moins20 : 24 rangs changés sur 40, déplacement maximal 3 ; hono_plus20 : 22 rangs changés, déplacement maximal 3 ; serv_moins20 : déplacement maximal 4 ; Scénarios de variation de poids : 9 ou 10 membres du top 10 conservés

Incertitude : Les notes individuelles, la renormalisation exacte des poids et les permutations internes du top 10 ne sont pas fournies.

### A-15 · City Immobilier : les points de publication et de TTC ne sont pas étayés par le texte relu

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Sur le texte seul, les 67 points de publication d’un barème et les 30 points TTC ne sont pas confirmés ; ils sont impossibles à juger pour la page complète. Les zéros de payeur et de complétude sont cohérents avec le texte extrait, sans démontrer une absence sur l’ensemble du site. Un intitulé de page ne suffit pas à prouver la publication effective de tarifs.

Preuves : Points : publication 67/67, TTC 30/30, payeur 0/48, complétude 0/34 ; texte_page : titre « Nos honoraires », coordonnées et navigation, sans montants

Incertitude : Un document intégré ou dynamique peut ne pas apparaître dans l’extraction.

### A-16 · Quatre PDF ne permettent aucune validation des critères tarifaires détaillés

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Pour chacune des quatre agences, publication effective d’un barème, TTC, payeur et complétude sont impossibles à juger sur le contenu fourni. HTTP 200 confirme seulement l’accès actuel à un fichier, pas son contenu ni son accessibilité initiale. En particulier, le fichier accessible de Ciel Azur justifie une vérification du zéro de publication, mais ne suffit pas à le contredire.

Preuves : Les quatre relectures renvoient HTTP 200 mais status = contenu_insuffisant ; Villages et Cours : points 67, 30, 0, 34 ; Ciel Azur : points 0, 0, 0, 0 ; Myriam : points 67, 30, 48, 34

Incertitude : Aucun texte exploitable ni rendu visuel n’est fourni pour ces documents.

### A-17 · Immoshine : l’absence de barème sur l’accueil ne prouve pas son absence sur le site

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Les zéros de publication, TTC, payeur et complétude sont cohérents avec la seule page extraite, mais impossibles à confirmer à l’échelle du site. La relecture n’apporte pas de contradiction positive ; elle ne constitue pas davantage une recherche exhaustive.

Preuves : Quatre critères d’honoraires notés zéro le 22/11/2026 ; Relecture du 01/12/2026 limitée à http://www.immoshine.com/ ; Le texte fourni ne contient ni barème ni montants d’honoraires

Incertitude : Les pages secondaires, les mentions légales et les éventuels documents liés ne sont pas fournis.

### A-18 · Charabot : trois critères sont étayés, mais la complétude reste incertaine à cause de l’OCR

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

La publication, les montants TTC et l’identification du vendeur payeur sont confirmés. La complétude de toutes les tranches est impossible à confirmer à partir de cette extraction dégradée ; elle n’est pas pour autant certainement contredite dans le PDF. L’ancienneté du barème, modifié ou applicable en 2022 selon les parties, ne suffit pas à invalider ses tarifs.

Preuves : Points publiés : 67/67, 30/30, 48/48, 34/34 ; Texte : transactions à la charge du vendeur et taux TTC ; Tranche extraite « De50001 €à15000€ » et autres déformations OCR

Incertitude : Le rendu visuel du PDF peut lever les incohérences de transcription.

### A-19 · Les barèmes lisibles apportent aussi des confirmations et des pénalités justifiées

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Audrey Muratore et Century 21 : les quatre attributions 67/67, 30/30, 48/48 et 34/34 sont confirmées ; la clause de choix du payeur chez Audrey est explicite, même si elle n’impose pas un payeur unique. Neith : publication 67/67, TTC 30/30 et complétude 34/34 confirmés ; zéro payeur cohérent avec le texte. Countryside : publication 67/67 et couverture de tous les prix par un taux uniforme 34/34 confirmées ; zéro TTC justifié par l’affichage HT, malgré la TVA permettant une conversion ; zéro payeur cohérent avec son absence. Ces exemples ne soutiennent pas l’hypothèse d’erreurs systématiquement défavorables aux concurrentes.

Preuves : Audrey Muratore : TVA 20 % incluse, quatre tranches, payeur vendeur ou acquéreur selon mandat ; Century 21 Moulin de Brun : TVA incluse, trois tranches, rémunération à la charge des vendeurs ; Neith : montants TTC, tranches de 0 à au-delà de 301 000 euros, pas de payeur de vente explicite ; Countryside : taux de vente uniforme de 5 % sous l’intitulé HONORAIRES HT, TVA 20 %, pas de payeur de vente explicite

Incertitude : La validation concerne le contenu extrait et une lecture usuelle des seuils en euros, non un contrôle juridique exhaustif.

### A-20 · Le registre confirme quinze dates sans valider toutes les anciennetés

Catégorie : anciennete · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Sur 24 agences échantillonnées, 62,5 % ont une date concordante, 25 % un échec technique et 12,5 % aucun SIREN publié. Aucun écart de date n’est établi dans les cas comparables. Une erreur HTTP ne constitue pas une date erronée, et l’absence de SIREN ne permet pas de dater une société. Les résultats ne se généralisent pas aux 16 agences hors échantillon.

Preuves : registre_entreprises.counts : conforme 15, registre_injoignable 6, siren_non_publie 3 ; Les 15 lignes comparables ont date_publiee = date_registre ; V-10c et V-10e : aucune saisie manuelle de rachat ni exception déclarée

Incertitude : Les réponses du registre sont rapportées dans le paquet, sans consultation indépendante ; le cas d’identité de Courrin reste réservé.

### A-21 · Les calculs et les rangs sont déclarés intégralement reproduits

Catégorie : calcul · nature : declaration_site · gravité : info · concerne l’éditeur : non

Le contrôle déterministe rapporté constitue un argument favorable fort sur la cohérence arithmétique. Les sommes des poids et des critères sont cohérentes avec la présentation v6. La reproductibilité valide l’application d’une règle aux données saisies, pas la véracité de celles-ci ni la pertinence de la règle.

Preuves : recalcul.examined = 40 ; notes.conforme = 40 ; divergente = 0 ; frontiere_arrondi = 0 ; ranks_divergent = 0 ; Poids des six piliers : 43,6 + 19,9 + 17,9 + 10,1 + 4,7 + 3,8 = 100 ; Nombre de critères : 3 + 2 + 4 + 6 + 3 + 1 = 19

Incertitude : Les lignes individuelles de calcul et les fichiers sources ne sont pas fournis pour une nouvelle exécution indépendante.

### A-22 · Les contrôles de comptage et de traçabilité ne signalent pas d’anomalie

Catégorie : donnees · nature : declaration_site · gravité : info · concerne l’éditeur : oui

Le paquet ne fournit aucun indice de relecture sélective non enregistrée, de modification historique ou d’écart de comptage. Cela contredit une présomption d’irrégularité systématique. Ces contrôles restent internes au dispositif fourni et ne prouvent pas la fidélité aux plateformes originales.

Preuves : V-12a : aucun écart, même d’un avis, entre les deux nombres exportés ; V-12 : 39 plateformes relevées intégralement, sans écart signalé ; V-15a à V-15e : compteurs à zéro ; V-13a, V-13b, V-13d et V-13e : compteurs à zéro

Incertitude : Les deux nombres comparés proviennent des exports du site ; les journaux et l’historique détaillé ne sont pas joints.

### A-23 · Le tirage annoncé améliore l’auditabilité sans rendre toutes les observations contemporaines

Catégorie : methode · nature : declaration_site · gravité : info · concerne l’éditeur : oui

L’engagement d’un instantané et le recours annoncé à un aléa public sont des garanties de procédure utiles. L’échantillon couvre 60 % des agences, mais ses quatre ajouts ciblés ne sont pas aléatoires. Les relectures interviennent neuf à dix jours après les observations tarifaires : une différence ne doit pas être attribuée automatiquement à une erreur initiale sans comparaison des versions.

Preuves : echantillon : snapshot grasse/2026-11-29, engagement GitHub, seed et tour drand 34433812 ; bls_reverified = true ; bls_signature_verified_at_draw = true ; 24 agences : 20 tirage_aleatoire et 4 anciennete_comparable ; Points d’honoraires observés les 21–22 novembre ; relectures le 1er décembre

Incertitude : L’engagement, la signature et les documents historiques n’ont pas été vérifiés indépendamment.

## Points favorables au classement

- Le contrôle déterministe fourni rapporte 40 notes conformes sur 40 et aucun rang divergent.
- Les variantes documentaires conservent les dix membres du top 10 et ne déplacent au maximum qu’une place.
- Les variations de poids testées conservent au moins neuf membres du top 10, malgré des permutations fréquentes.
- Les quinze comparaisons de dates de société disponibles sont concordantes, sous réserve de l’identité de l’exploitant de Courrin.
- Plusieurs évaluations tarifaires, positives comme négatives, sont étayées par les textes relus.
- Les sociétés récentes ont une meilleure note moyenne que les anciennes malgré leur handicap mécanique d’ancienneté.
- Aucun écart de comptage, changement historique suspect ou défaut de traçabilité n’est signalé par les contrôles fournis.
- Le niveau des honoraires, HTTPS, la confidentialité et l’estimation en ligne sont annoncés comme non notés : il ne faut pas leur attribuer directement les écarts de score.
- Le tirage public et l’engagement d’un instantané constituent des garanties procédurales annoncées, quoique non vérifiées extérieurement ici.

## Points défavorables au classement

- L’éditeur est une entreprise immobilière concurrente des agences évaluées.
- Les avis au profil non précisé représentent 71,4 % des avis comptés ; leur exclusion change 33 rangs et jusqu’à 15 places.
- Les données primaires et les classifications d’avis ne sont pas validées indépendamment ; huit écarts de partage restent à expliquer.
- La discordance d’exploitant de Courrin fragilise l’attribution de son ancienneté.
- Des points de complétude tarifaire sont insuffisamment étayés et le texte de Parfum laisse une plage de prix non couverte.
- Le forfait d’illisibilité peut mesurer les limites de collecte de l’outil plutôt que la transparence réelle des agences.
- Les redistributions de poids et l’ancienneté neutre ne sont pas sans effet sur les rangs.
- La référence niçoise et les choix de pondération ne sont pas validés comme adaptés au marché grassois.

## Instructions suspectes repérées dans les données


## Limites

- Audit limité au paquet fourni : aucune URL, signature, empreinte ou réponse de registre n’a été consultée ou vérifiée extérieurement.
- Les résultats du moteur déterministe et des scénarios sont rapportés comme tels ; les calculs complets n’ont pas été réexécutés faute de fichiers individuels.
- Absence du classement détaillé des 40 agences, des textes d’avis, des profils et des journaux complets : impossible d’identifier toutes les erreurs ou leurs bénéficiaires.
- Le texte public intégral et son historique manquent ; les champs documentaires du paquet combinent règles, réserves et précisions possiblement ajoutées.
- Les relectures de barèmes sont postérieures aux observations initiales ; les empreintes seules ne prouvent pas l’identité des versions à ces deux dates.
- Les extractions PDF ou HTML ne remplacent pas un contrôle visuel, notamment pour les tableaux, scans, contenus dynamiques et documents intégrés.
- Les scores bruts des critères d’honoraires totalisent jusqu’à 179 points ; leur conversion individuelle complète en note n’est pas fournie, donc aucun effet de correction tarifaire sur les rangs n’est inventé.
- Aucun groupe spécifique aux agences sans site n’est fourni : leur traitement et leur désavantage éventuel ne sont pas quantifiables.
- Les différences entre groupes ne démontrent pas de causalité ; volume d’avis, ancienneté, activités et appartenance à un réseau peuvent être corrélés.
- Les données ne permettent pas de conclure à une manipulation du classement.
