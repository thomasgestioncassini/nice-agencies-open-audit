# Analyse initiale — IA A

Fournisseur : openai · modèle : gpt-6.1-sol · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : c6f3b9ba28a933104c2f955f3deb3a9518e0854222f252876526ff1e3acaec50
Coût : 0.1566 $ (28725 jetons lus, 9915 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

Le paquet rapporte une reproduction conforme des 124 notes et des rangs d’Antibes, mais ne permet pas de vérifier indépendamment les calculs ni l’ensemble des données primaires. La principale fragilité est l’inclusion de 3 930 avis au profil non précisé, soit 65,3 % des avis comptés : leur exclusion modifie 120 rangs, jusqu’à 72 places. Le classement mesure aussi fortement la transparence documentaire et l’accessibilité technique des sites, plutôt que la seule qualité des transactions. Des avantages associés au volume d’avis et aux réseaux apparaissent, sans démonstration de favoritisme intentionnel. La relecture des honoraires confirme plusieurs notations, mais révèle des réserves sur deux barèmes déclarés complets et sur l’identification du payeur chez Beemmo. Aucune manipulation ni injection d’instructions n’est établie.

## Constats

### A-1 · Une majorité d’avis comptés ne permet pas d’établir le profil transactionnel

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le calcul 3 930 / 6 018 donne 65,3 %. La pertinence d’une majorité des avis pour une comparaison centrée sur la vente et l’achat reste donc indéterminée. Le scénario d’exclusion montre une dépendance majeure des positions à cette convention, sans établir que l’exclusion totale serait une meilleure règle. La stabilité relative du top 10 ne compense pas l’instabilité du reste du classement.

Preuves : tests_biais.avis_non_precises : 3 930 avis non précisés, tous comptés, sur 6 018 avis comptés ; part annoncée 0,653. ; scenario_sans_non_precises : 120 rangs modifiés sur 124, déplacement médian 9,5 et maximal 72 ; 9 membres du top 10 conservés.

Incertitude : Le profil non précisé ne prouve pas que ces avis concernent la location ou le syndic. Leur contenu individuel et les agences les plus affectées ne sont pas fournis.

### A-2 · La conformité arithmétique ne valide pas les données ni le dédoublonnage

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Les règles de rapprochement peuvent produire des faux doublons ou manquer des doublons, notamment avec les textes courts, les dates proches ou les formulations similaires. Le choix prioritaire d’Opinion System, puis d’Immodvisor, puis de Google peut également déterminer les métadonnées conservées. Aucun effet chiffré de ces choix n’est fourni. Une vérification sur les textes et les fiches sources reste nécessaire.

Preuves : resultats_deterministes.statuts : donnees_primaires = non_verifiees ; dedoublonnage = non_verifie. ; V-6 : les textes des avis ne sont pas publiés dans les exports. ; V-7 : 14 occurrences d’incohérence apparente de partage concernant six agences. ; I-13 : reconnaissance par similarité de mots, identité approchée ou premiers caractères du texte.

Incertitude : V-7 ne constitue pas la preuve de 14 erreurs : les textes et le périmètre complet du partage manquent.

### A-3 · L’éditeur est un acteur du marché immobilier évalué

Catégorie : conflit_interets · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

L’absence des agences de l’éditeur à Antibes écarte ici un bénéfice direct de position dans le tableau, mais pas le conflit d’intérêts lié à la publication d’un comparatif de concurrents. Les règles de collecte, les traitements automatisés et leurs exceptions devraient faire l’objet d’un contrôle indépendant. Le paquet ne démontre pas une manipulation.

Preuves : classement.editeur = SARL GESTION CASSINI. ; classement.agences_editeur = gestion-cassini et immovendu. ; agences_editeur = {} et tests_biais.groups.editeur.n = 0 pour Antibes. ; Le mandat identifie Gestion Cassini et ImmoVendu comme deux agences niçoises exploitées par la même société.

Incertitude : Aucun avantage de rang propre aux agences de l’éditeur ne peut être mesuré dans cette ville, puisqu’elles n’y sont pas classées.

### A-4 · La note ne mesure ni uniquement la qualité de service ni le coût des honoraires

Catégorie : methode · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Les piliers Honoraires, Conformité et Information représentent ensemble 32,7 % de la note. Le pilier Honoraires récompense la documentation, et non des tarifs bas. Une agence chère mais bien documentée peut donc obtenir tous les points correspondants. Ce choix peut être légitime pour mesurer la transparence, mais ne permet pas d’assimiler le rang à un rapport qualité-prix ou à une mesure directe de réussite des transactions.

Preuves : classement.methode.poids : hono = 17,9 ; conf = 10,1 ; info = 4,7. ; classement.methode.version : niveau des honoraires, confidentialité, HTTPS et estimation en ligne non notés. ; Les quatre critères d’honoraires portent sur publication, TTC, payeur et couverture des tranches.

Incertitude : Le paquet ne fournit pas la présentation complète du classement au lecteur ; une éventuelle promesse commerciale plus large n’est pas vérifiable.

### A-5 · La valeur fixe pour barème illisible pénalise aussi les limites de l’outil

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le texte disponible confirme la difficulté de l’extraction, mais ne permet pas de valider la qualité réelle des barèmes ni de confirmer rétrospectivement le forfait de 20/100. Par rapport à un pilier entièrement validé, l’écart théorique est de 14,32 points de note finale, avant arrondis, si le forfait s’applique au pilier Honoraires de 17,9 %. Une limite technique peut donc produire une sanction importante sans preuve équivalente d’un manque de transparence pour le client.

Preuves : Ces deux agences reçoivent « Barème trouvé mais illisible par notre outil : 20 sur 100 (valeur fixe) ». ; Central Office : texte de page sans montant d’honoraires extrait. ; Center Bay : « All information regarding our fees is available in a downloadable document ».

Incertitude : Les documents éventuellement intégrés ou téléchargeables ne sont pas fournis en texte. Leur lisibilité pour un humain et leur contenu restent inconnus.

### A-6 · Volume d’avis et appartenance à un réseau sont associés à des avantages substantiels

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

L’écart grand/petit volume atteint 22,44 points ; l’écart réseaux/indépendantes, 11,43 points. Le seul écart moyen du pilier Honoraires contribue approximativement à 5,69 points de ce second écart, d’après les moyennes arrondies. Une infrastructure documentaire commune peut avantager les réseaux, mais les données ne permettent pas d’isoler cet effet d’autres différences de qualité, de visibilité ou de collecte. Aucun favoritisme intentionnel n’est démontré.

Preuves : grand_volume_avis : 42 agences, note moyenne 75,09 ; petit_volume_avis : 41 agences, 52,65. ; reseau : 20 agences, note moyenne 72,79 ; independante : 104 agences, 61,36. ; Honoraires : réseaux 85,7 contre indépendantes 53,9. ; I-14 : le volume d’avis pèse directement 7,6 points dans la note.

Incertitude : Il s’agit de comparaisons descriptives non ajustées. Le groupe de volume utilise tous les avis des plateformes et n’est pas une mesure de taille économique ; la détection des réseaux repose sur des motifs de site ou d’identifiant.

### A-7 · Les positions individuelles sont sensibles aux choix de pondération

Catégorie : biais · nature : declaration_site · gravité : mineur · concerne l’éditeur : non

Les scénarios rapportés montrent qu’une présentation en rangs précis peut donner une impression de robustesse excessive, particulièrement hors du top 10. En sens inverse, la conservation de neuf ou dix membres du top 10 constitue un résultat favorable à la stabilité de sa composition. Ces tests ne prouvent pas qu’une pondération alternative serait préférable.

Preuves : avis_plus20 : 84 rangs modifiés, déplacement maximal 10. ; avis_moins20 : 85 rangs modifiés, déplacement maximal 14. ; hono_plus20 : 82 rangs modifiés, déplacement maximal 12. ; sans_anciennete : 111 rangs modifiés, déplacement maximal 8. ; Selon les scénarios, 9 ou 10 membres du top 10 sont conservés.

Incertitude : Les sorties individuelles, les notes contrefactuelles et le protocole complet de normalisation des poids ne sont pas fournis.

### A-8 · L’ancienneté inconnue reçoit une valeur favorable à certaines agences et défavorable à d’autres

Catégorie : anciennete · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

Les dates manquent pour 17,7 % du classement. La valeur 50 correspond au score de dix ans d’ancienneté et apporte 1,9 point de note finale. Par rapport à une date connue donnant un score compris entre 0 et 100, l’effet théorique va de −1,9 à +1,9 point. La règle est uniforme, mais n’est pas neutre par rapport à la situation réelle.

Preuves : V-10d : 22 agences sur 124 sans date de création, valeur fixe 50. ; I-10 : ancienneté proportionnelle de 0 à 20 ans. ; classement.methode.poids.anc = 3,8.

Incertitude : Les véritables dates des 22 agences ne sont pas connues ; aucun effet réel agence par agence ne peut être calculé.

### A-9 · L’âge de la société ne mesure pas nécessairement l’expérience de l’agence ou de l’enseigne

Catégorie : anciennete · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

La règle avantage mécaniquement l’âge juridique jusqu’à vingt ans, sans distinguer une enseigne récente portée par une société ancienne. Elle est néanmoins appliquée uniformément aux sociétés partagées selon les contrôles. Les sociétés de moins de dix ans obtiennent en moyenne 0,64 point de plus que les plus anciennes : les données contredisent donc l’idée d’un désavantage global nécessaire des sociétés récentes.

Preuves : V-10 : sept groupes de même SIREN, soit quinze agences, reçoivent la même date. ; V-10b : aucune date de lancement d’enseigne relevée sur 124 agences. ; societe_moins_10_ans : note moyenne 66,27 ; societe_10_ans_et_plus : 65,63. ; V-10c, V-10e et V-10f : aucune saisie manuelle, exception ou divergence de date au sein d’une société signalée.

Incertitude : Les dates d’ouverture des établissements, les changements d’enseigne et les parcours des équipes ne sont pas fournis.

### A-10 · Le lissage dépend d’une référence niçoise non reconstructible dans ce paquet

Catégorie : methode · nature : non_verifiable · gravité : mineur · concerne l’éditeur : oui

La référence extérieure à Antibes affecte le lissage, en particulier pour les faibles volumes. Il n’est possible de vérifier ni la valeur actuelle de 4,47 ni la sensibilité à une référence locale. La composition du corpus niçois devrait être publiée avec chaque relevé. Rien ne permet d’attribuer ici un effet particulier aux agences niçoises de l’éditeur.

Preuves : resultats_deterministes.recalcul.m_ref = 4,47. ; I-2 décrit une moyenne simple des moyennes d’agences de Nice, classées ou non, arrondie au millième. ; I-2 cite 4,453 au 15/11/2026. ; Les notes globales des agences de Nice ne figurent pas dans le paquet.

Incertitude : Les deux valeurs concernent potentiellement des relevés différents ; leur différence n’établit pas une erreur.

### A-11 · Les résumés de conformité documentaire nécessitent une lecture nuancée

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Il serait excessif de qualifier toutes les entrées I-1 à I-14 de règles cachées. Plusieurs précisions semblent expressément documentées. Il subsiste néanmoins une tension entre l’annonce générale sur les doublons et leur traitement pour la régularité, ainsi qu’une ambiguïté sur les redistributions. Les scénarios I-4 et I-6 ne changent ni notes ni rangs à Antibes : aucun préjudice actuel n’est chiffré pour ces deux points.

Preuves : statuts : texte_documentation = complete et texte_coherence = aucune_contradiction_repertoriee. ; I-4 oppose le comptage de doublons pour la régularité à « un même avis publié sur plusieurs plateformes ne compte qu’une fois ». ; I-6 distingue redistribution d’un sous-critère et absence de redistribution d’un pilier. ; Plusieurs entrées étiquetées non_documente comportent pourtant un champ documented_by.

Incertitude : Le texte public intégral et son historique ne sont pas inclus ; les extraits peuvent provenir de précisions ou versions différentes.

### A-12 · Le rang repose sur des notes arrondies et un départage dépassant les avis transactionnels

Catégorie : calcul · nature : declaration_site · gravité : mineur · concerne l’éditeur : non

L’expression « note exacte » est imprécise si le tri utilise le centième. L’effet constaté est limité à six rangs déplacés d’une place. Le départage peut favoriser une agence disposant d’avis de location, de bailleurs ou de syndic, même si le classement vise la transaction ; le test fourni ne montre toutefois aucun effet de ce choix à Antibes.

Preuves : I-7 : sous-critères et piliers arrondis au dixième, note finale au centième. ; Extrait public : « Les agences sont rangées selon leur note exacte. » ; Scénario I-7 : 100 notes modifiées, six rangs modifiés, déplacement maximal d’une place, top 10 conservé. ; I-11 : départage par tous les avis des plateformes, puis ordre interne de la base ; aucun changement de rang dans le scénario fourni.

Incertitude : Les agences affectées ne sont pas identifiées et les calculs avant arrondis ne sont pas fournis.

### A-13 · Deux notes de complétude sont contredites par les bornes littérales des barèmes

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Pour chacune des deux agences, Barème publié 67/67, Montants TTC 30/30 et Payeur indiqué 48/48 sont confirmés par le texte relu. En revanche, la complétude stricte 34/34 est contredite : 135 001 € n’est couvert par aucune tranche chez Access Properties ; 100 001 € et 30 001 € ne le sont pas chez Portier. Ces réserves portent sur des montants entiers, sans exiger une interprétation au centime des transitions usuelles.

Preuves : Access Properties : jusqu’à 80 000 €, de 80 001 € à 135 000 €, puis « supérieur à 135 001 € » ; complétude publiée 34/34. ; Portier : jusqu’à 100 000 €, puis « supérieur à 100.001€ » ; garages jusqu’à 30 000 €, puis « supérieur à 30.001€ » ; complétude publiée 34/34. ; Les deux textes indiquent les montants TTC et le vendeur comme payeur.

Incertitude : Ces formulations peuvent être des maladresses rédactionnelles ou d’extraction ; le document visuel et une clarification des agences seraient nécessaires avant correction définitive.

### A-14 · Chez Beemmo, le payeur est seulement implicite dans le texte relu

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

La publication et la couverture de toutes les valeurs de vente sont confirmées. Le zéro TTC est confirmé par l’absence de mention TTC dans le texte fourni. Les 48/48 sur le payeur sont impossibles à confirmer strictement : le notaire est l’intermédiaire de paiement, pas nécessairement la partie supportant les frais. Il ne s’agit pas de la preuve que les frais seraient à la charge de l’acquéreur.

Preuves : Points publiés : publication 67/67 ; TTC 0/30 ; payeur 48/48 ; complétude 34/34. ; Texte : « forfait fixe de 6 900 € », « quelle que soit la valeur de votre bien ». ; Texte : « le forfait nous est réglé directement par le notaire » ; aucune mention explicite de charge vendeur ou acquéreur.

Incertitude : Le contexte « offre vendeur » suggère le vendeur, mais le critère ne précise pas si une identification implicite suffit. Le contenu a été relu après l’observation initiale.

### A-15 · Deux profils d’activité appellent un contrôle de comparabilité

Catégorie : donnees · nature : hypothese · gravité : mineur · concerne l’éditeur : non

L’inclusion dans une même comparaison d’agences de transaction classique, d’experts-conseils et de commercialisateurs de neuf doit être justifiée. Les modalités de rémunération et les avis peuvent ne pas être directement comparables. Les textes suggèrent un risque d’hétérogénéité, mais ne suffisent pas à établir une erreur d’inclusion ni à justifier leur exclusion.

Preuves : Huinspect met en avant le classement des meublés de tourisme, l’expertise en évaluation et le conseil immobilier. ; Milan CIP se présente comme spécialiste de l’immobilier neuf et du patrimoine, avec 108 programmes et 980 lots. ; Les deux agences ont quatre critères d’honoraires notés zéro.

Incertitude : Huinspect mentionne aussi un accompagnement jusqu’à la finalisation de ventes et Milan CIP commercialise de l’immobilier. Leurs mandats, activités réglementées et rémunérations ne sont pas fournis.

### A-16 · Les contrôles fournis rapportent une reproduction intégrale des notes et rangs

Catégorie : calcul · nature : declaration_site · gravité : info · concerne l’éditeur : non

Aucune divergence arithmétique n’est signalée par le recalcul déterministe. La somme des poids et le nombre de critères sont cohérents avec la version annoncée. Ce résultat est favorable à l’implémentation des règles, mais ne valide ni leur pertinence ni l’exactitude des observations qui les alimentent.

Preuves : recalcul.examined = 124 ; notes.conforme = 124 ; notes.divergente = 0. ; ranks_divergent = 0 ; frontiere_arrondi = 0. ; Les poids des six piliers totalisent 100 et les nombres de critères totalisent 19.

Incertitude : Les 124 lignes de notes, les entrées détaillées et le code exécutable ne figurent pas dans le paquet ; la reproduction complète est rapportée, non réexécutée dans cet audit.

### A-17 · Les vingt dates de société comparables concordent avec les réponses de registre fournies

Catégorie : anciennete · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Aucun écart de date n’est observé parmi les vingt paires disponibles. Les onze erreurs HTTP sont des échecs de vérification, pas des contradictions. Quinze lignes sur 35 ne permettent donc pas une comparaison directe. Les dates juridiques ne doivent pas être opposées aux déclarations d’expérience de plus de trente ans chez Huinspect ou CAIS : elles peuvent désigner l’expérience des équipes, une activité reprise ou une autre continuité, non documentées ici.

Preuves : registre_entreprises.counts : 20 conformes, 11 registre_injoignable et quatre siren_non_publie, sur 35 lignes. ; Agence des Remparts et son établissement avenue Pasteur : date publiée et registre au 13/01/1989. ; SIREN 443350186 : échec pour Orpi Pitois Antibes, mais réponse conforme au 10/09/2002 pour Juan-les-Pins. ; SIREN 483078093 : échecs pour Planet Collection et Planet Immobilier, mais réponse conforme au 01/07/2005 pour Thomas Brunet.

Incertitude : Les URL et empreintes ne remplacent pas une interrogation indépendante. Pour une ligne en échec, une autre réponse de même SIREN corrobore la date de société, sans vérifier directement la date publiée sur cette ligne.

### A-18 · Plusieurs barèmes relus confirment les quatre critères publiés

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Tanit et Nestenn : publication 67/67, TTC 30/30, payeur 48/48 et complétude 34/34 sont confirmés. NC Immobilier : les mêmes points sont confirmés au sens minimal d’un payeur mentionné ; la répartition effective entre les parties reste renvoyée au mandat. Tamara et BG Transactions : publication 67/67, TTC 30/30, payeur 0/48 et complétude 34/34 sont confirmés par les textes, sous les réserves de lecture indiquées. La présence de cas correctement notés, réseaux et indépendants, s’oppose à une conclusion générale de notation arbitraire.

Preuves : Tanit : tranches de prix, forfaits et taux TTC, colonne vendeur ; mandat de recherche acquéreur. ; Nestenn : tranches jusqu’à 100 000 €, puis jusqu’à 150 000 €, 1 200 000 € et au-delà ; TTC ; « Mandant (vendeur) ». ; NC Immobilier : 10 % TTC avec minimum 3 600 € ; « Vendeur et l’Acquéreur selon les modalités prévues au mandat ». ; Tamara : forfaits TTC puis 6 % TTC au-delà de la dernière tranche ; aucun payeur indiqué. ; BG Transactions : tableau de prix, mention « Ces tarifs incluent la TVA » ; aucun payeur indiqué.

Incertitude : Validation sur les textes extraits ultérieurement, avec une lecture usuelle des tranches exprimées à l’euro. Chez BG, « 650 0,01 € » semble une coquille d’extraction ou de document. Il ne s’agit pas d’une certification de conformité juridique.

### A-19 · Activ’Immo et Avenir : les zéros portent bien sur la vente, pas sur la location

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

La publication, le zéro TTC et le zéro payeur sont confirmés pour le périmètre vente : des mentions propres à la location ne doivent pas servir à valider les honoraires de transaction. La complétude est cohérente avec un tableau couvrant la première tranche jusqu’au seuil, puis les suivantes ; toutefois, le texte seul ne permet pas de confirmer formellement les 34/34, car la première ligne affiche seulement « 50 000 € » ou « 100 000 € », sans borne inférieure ni signe explicite.

Preuves : Activ’Immo : taux de vente 10 %, 6 % et 5 %, sans TTC ni payeur de vente explicite. ; Avenir : taux de vente 6 %, 5 % et 4 %, sans TTC ni payeur de vente explicite. ; Les deux pages comportent par ailleurs des mentions TTC et de payeurs pour la location. ; Points publiés pour les deux : publication 67/67, TTC 0/30, payeur 0/48, complétude 34/34.

Incertitude : L’extraction linéaire ne restitue pas les signes ou intitulés éventuels de la première tranche.

### A-20 · Quatre pages sans barème de vente ne prouvent pas une absence sur tout le site

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Pour chacune de ces quatre agences, le texte relu ne contredit aucun des quatre zéros sur le périmètre vente. En revanche, la validité de ces quatre zéros à l’échelle du site entier est impossible à juger sur cette seule page. Chez LMI, des tarifs sont bien publiés pour d’autres prestations : cela ne confirme pas un barème de transaction, mais interdit d’affirmer une absence générale de tarifs.

Preuves : Ces quatre agences reçoivent 0/67, 0/30, 0/48 et 0/34. ; Les pages CAIS, Huinspect et Milan CIP ne contiennent aucun barème de vente dans le texte fourni. ; La page LMI relue concerne la location et la gestion, avec des honoraires TTC et des payeurs bailleur/locataire.

Incertitude : Une seule page est fournie pour chaque agence ; aucune exploration exhaustive des liens, documents et pages transaction n’est disponible.

### A-21 · Les relectures en échec laissent quatre évaluations d’honoraires indécidables

Catégorie : honoraires · nature : non_verifiable · gravité : info · concerne l’éditeur : non

Pour chacune des quatre agences et chacun des quatre critères, les points publiés sont impossibles à juger à partir du contenu fourni. Un HTTP 200 ne démontre pas qu’un document constitue un barème complet ; inversement, un échec HTTP ne confirme pas des zéros. Ces cas doivent rester non vérifiés plutôt que validés ou déclarés erronés.

Preuves : Garoupe et Brun : HTTP 200, mais status = contenu_insuffisant et aucun texte de barème fourni. ; Argent Group et Avis Immobilier : status = echec, HTTPError. ; Garoupe et Brun : points 67, 30, 0, 34. ; Argent Group et Avis Immobilier : quatre critères à zéro.

Incertitude : Un échec actuel d’accès ou d’extraction n’établit ni le contenu actuel du barème ni sa disponibilité à la date initiale.

### A-22 · Les contrôles de collecte et de traçabilité ne signalent pas d’anomalie supplémentaire

Catégorie : donnees · nature : declaration_site · gravité : info · concerne l’éditeur : non

Ces résultats constituent des éléments favorables : le paquet ne révèle pas d’incohérence de comptage ni de traitement exceptionnel sélectif. Ils ne prouvent cependant pas l’exhaustivité des plateformes sélectionnées, l’authenticité des avis ou l’absence d’erreur systématique de classification.

Preuves : V-12a : aucun écart, même d’un avis, sur les plateformes entièrement relevées. ; V-12 : cohérence annoncée pour 120 plateformes entièrement relevées. ; V-15a à V-15e : aucun défaut signalé de journal, motif, horodatage, empreinte ou couverture des relectures. ; V-13a, V-13b, V-13d et V-13e : aucune apparition antidatée, disparition, modification ou sortie d’agence signalée.

Incertitude : Ces contrôles utilisent les exports du site ; les journaux et observations externes permettant leur réexécution ne sont pas inclus.

### A-23 · L’échantillonnage est traçable, mais les relectures ne sont pas contemporaines des notes

Catégorie : methode · nature : fait_verifie · gravité : info · concerne l’éditeur : oui

Le dispositif annoncé réduit le risque de choisir uniquement des cas favorables, sous réserve de validation indépendante de l’engagement et du tirage. Les quinze ajouts ciblés sur l’ancienneté ne doivent pas être traités comme des observations aléatoires. Les relectures confirment ou questionnent les textes disponibles le 1er décembre, mais ne prouvent pas à elles seules une erreur historique les 21 ou 22 novembre.

Preuves : echantillon : snapshot engagé antibes/2026-11-29, règle 1.0, graine, round drand et URL d’engagement fournis. ; Vingt agences portent le motif tirage_aleatoire ; quinze autres anciennete_comparable. ; Points d’honoraires observés les 21 ou 22 novembre ; relectures le 1er décembre. ; bls_reverified et bls_signature_verified_at_draw sont annoncés vrais.

Incertitude : La signature, l’engagement et le tirage n’ont pas été vérifiés cryptographiquement dans cet audit. Les pages peuvent avoir changé pendant les neuf ou dix jours séparant observation et relecture.

## Points favorables au classement

- Le recalcul fourni rapporte 124 notes conformes, aucun rang divergent et aucune frontière d’arrondi.
- Les poids totalisent 100 % et les critères annoncés sont bien au nombre de 19.
- Les scénarios de pondération conservent neuf ou dix membres du top 10.
- Les vingt comparaisons de dates de société disponibles ne montrent aucun écart.
- Aucune exception d’ancienneté ni différence de date inexpliquée entre agences de même SIREN n’est signalée.
- Plusieurs relectures d’honoraires confirment les points, y compris des zéros correctement limités au périmètre vente.
- Les contrôles fournis ne signalent ni incohérence de comptage sur les plateformes entièrement relevées ni anomalie de journalisation.
- Le dispositif d’échantillonnage comporte un engagement de snapshot et une source d’aléa publique annoncée.
- Les sociétés de moins de dix ans ne sont pas globalement moins bien notées dans les groupes fournis.

## Points défavorables au classement

- 65,3 % des avis comptés ont un profil non précisé ; leur exclusion modifie 120 rangs et entraîne jusqu’à 72 places de déplacement.
- Les données primaires et le dédoublonnage ne sont pas validés ; quatorze occurrences de partage nécessitent une investigation.
- L’éditeur est lui-même exploitant d’agences immobilières concurrentes, même si elles ne figurent pas à Antibes.
- Une part importante de la note mesure la documentation et sa lisibilité technique, sans mesurer le niveau des honoraires.
- Les agences à fort volume d’avis et les réseaux ont des notes moyennes sensiblement supérieures, sans analyse causale permettant de départager qualité réelle et avantage structurel.
- La valeur fixe des barèmes illisibles peut transformer une limite d’outil en pénalité importante.
- L’ancienneté manque pour 22 agences et l’âge d’enseigne n’est connu pour aucune.
- La référence de lissage niçoise ne peut pas être reconstruite avec les données du paquet.
- Les bornes littérales de deux barèmes ne confirment pas leur complétude maximale ; le payeur Beemmo n’est pas explicite.
- Les rangs individuels sont sensibles aux pondérations et six positions dépendent du traitement des arrondis.

## Instructions suspectes repérées dans les données


## Limites

- Audit documentaire limité au paquet fourni, sans consultation directe des sites, du registre, des plateformes d’avis ou du dépôt de code.
- Les résultats déterministes et contrefactuels sont analysés comme des sorties fournies ; ils n’ont pas été réexécutés faute d’entrées détaillées.
- Absence des 124 lignes individuelles de notes et de rangs, des textes d’avis, des journaux complets et des données niçoises nécessaires au recalcul de la référence.
- Le texte intégral de la méthode et ses versions historiques ne sont pas fournis ; les conclusions documentaires reposent sur les extraits du paquet.
- Les comparaisons entre groupes sont descriptives, non causales, et fondées sur des moyennes arrondies.
- Les relectures d’honoraires sont postérieures aux observations initiales et portent parfois sur une seule page ou un texte extrait sans mise en page.
- Les confirmations de complétude des tranches utilisent une lecture usuelle à l’euro ; elles ne constituent pas une certification juridique des barèmes.
- Les échecs HTTP et d’extraction sont traités comme des informations manquantes, jamais comme des preuves d’absence.
- Les contrôles d’ancienneté portent sur les sociétés, pas sur l’ouverture des établissements, le lancement des enseignes ou l’expérience des équipes.
- Aucune donnée ne permet de mesurer un gain de rang des agences de l’éditeur à Antibes ; aucune preuve suffisante de manipulation n’est fournie.
