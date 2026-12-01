# Analyse initiale — IA A

Fournisseur : openai · modèle : gpt-6.1-sol · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : 00657fb4888476b62ee844c6019efcc7be0f53180860eccfbd08e8cdc80a786d
Coût : 0.1687 $ (35189 jetons lus, 9829 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

Le paquet rapporte une reproduction conforme des notes et des rangs des 111 agences, mais cela ne valide ni les données primaires ni les choix de méthode. Le principal risque est le poids des avis au profil non précisé : ils représentent 72,2 % des avis comptés et leur exclusion modifierait 100 rangs, jusqu’à 58 places. La relecture fait également apparaître une pénalisation technique à réexaminer pour Europazur, plusieurs appréciations de complétude fragiles et un SIREN disponible dans un barème mais absent des données structurées. Les comparaisons montrent des avantages associés au volume d’avis, aux réseaux et à la diversité des activités, sans démontrer leur origine causale. L’éditeur demeure en conflit d’intérêts concurrentiel, même sans agence présente dans ce classement. Aucune manipulation n’est établie par les éléments fournis.

## Constats

### A-1 · Le classement dépend fortement d’avis dont le profil n’est pas précisé

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

La majorité des avis retenus ne permet pas de confirmer le profil vente ou achat recherché. Leur inclusion peut introduire des avis d’autres activités, mais leur exclusion systématique pourrait aussi retirer des avis pertinents. La forte sensibilité impose une validation sur échantillon des classifications et une présentation explicite de cette incertitude.

Preuves : tests_biais.avis_non_precises : 3 715 avis non précisés, tous comptés, sur 5 143 avis comptés ; part_dans_les_avis_comptes : 0,722 ; exclus_faute_de_profil : 0 ; scenario_sans_non_precises : 100 rangs changés, déplacement maximal 58, médian 9, top10_inchanges 6

Incertitude : Les textes et les profils individuels ne sont pas fournis ; le scénario d’exclusion n’est pas nécessairement une meilleure méthode.

### A-2 · L’éditeur reste un concurrent intéressé, sans avantage local mesurable dans le paquet

Catégorie : conflit_interets · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

L’absence des deux agences niçoises dans le classement de Cagnes-sur-Mer n’annule pas le conflit d’intérêts : leur exploitant évalue des concurrents régionaux. Ce risque justifie une gouvernance et une validation indépendantes, mais ne constitue pas une preuve de manipulation. Les groupes « éditeur » vides ne doivent pas être interprétés comme un test démontrant l’absence de favoritisme.

Preuves : classement.editeur : SARL GESTION CASSINI ; classement.agences_editeur : gestion-cassini, immovendu ; agences_editeur : objet vide ; tests_biais.groups.editeur.n : 0

Incertitude : Aucune donnée locale ne permet de calculer un bénéfice de rang ou de note pour les agences de l’éditeur.

### A-3 · Europazur : la pénalité pour illisibilité est contredite par la relecture disponible

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le forfait technique de 20/100 n’est pas confirmé par le texte relu, qui est exploitable. Publication : confirmée ; montants TTC : confirmés ; payeur vendeur ou acquéreur : non indiqué ; complétude : fragile, car « supérieur à 400 000 € » laisse exactement 400 000 € sans tranche explicite après 399 999 €. Il faut réévaluer les critères séparément plutôt que maintenir une sanction d’outil. L’effet sur la note et le rang n’est pas calculable avec certitude à partir du seul extrait.

Preuves : points_publies : « Barème trouvé mais illisible par notre outil », 20/100, observation du 21/11/2026 ; Relecture du 01/12/2026 : HTTP 200, PDF, status lu, text_truncated false ; texte_page : tranches de transaction, taux TTC, forfaits garage et cave

Incertitude : La relecture est postérieure de dix jours à l’observation ; l’identité du document aux deux dates n’est pas démontrée.

### A-4 · Trois notes maximales de complétude des barèmes sont insuffisamment étayées

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Aequalis : publication 67/67 confirmée ; TTC 30/30 confirmé comme présence d’indications TTC ; payeur 0/48 confirmé pour la vente, les mentions de preneur concernant la location ; complétude 34/34 contredite par la borne de 150 000 € non couverte et une couverture des villas peu claire. Immo-Sud : publication 67/67 confirmée ; TTC 0/30 et payeur 0/48 confirmés par leur absence dans le texte ; complétude 34/34 contredite en lecture littérale, notamment à 1 000 000 €, avec une première tranche ambiguë. Mavimo : publication 67/67 et TTC 30/30 confirmés ; payeur 0/48 confirmé ; complétude 34/34 impossible à confirmer sans résoudre « 25 00 ». Il ne faut pas corriger silencieusement ces textes.

Preuves : Les trois agences reçoivent 34/34 pour « Barème complet » ; Aequalis : appartement < 150 000 €, puis appartements/villas > 150 000 € ; Immo-Sud : « 149 000 € 9 000 € », « 150 000 € - 999 999 € 6 % », « > 1 000 000 € 5 % » ; Mavimo : « Biens < à 25 00 Euros », puis tranche commençant à 25 000 €

Incertitude : La mise en page des originaux ou une erreur d’extraction peut expliquer certaines anomalies ; les documents relus datent du 01/12, les points du 21/11.

### A-5 · Le volume d’avis est associé à un écart majeur de note

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

L’écart grand/petit volume atteint 19,46 points de note et 29,8 points de pilier Avis. La méthode valorise explicitement le volume, mais le lissage et la régularité peuvent également renforcer sa relation avec le résultat. Il s’agit d’un avantage structurel lié à la visibilité et à l’accumulation d’avis, pas d’une preuve que les grandes agences offrent un meilleur service.

Preuves : Petit volume : n=37, note moyenne 53,37, pilier Avis 50,3 ; Grand volume : n=37, note moyenne 72,83, pilier Avis 80,1 ; Méthode v6 : qualité 30,1 %, volume 7,6 %, régularité 5,9 %

Incertitude : Les groupes diffèrent aussi sur les autres piliers ; le volume d’avis n’est pas une mesure directe de la taille de l’agence.

### A-6 · Les agences de vente seule sont nettement défavorisées dans le pilier Honoraires

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

L’écart atteint 9,63 points de note et 35,2 points d’Honoraires. À poids constant, le seul écart moyen de ce pilier représente environ 6,30 points de note, sans constituer une estimation causale. Il faut vérifier que des prestations non exercées ne sont pas assimilées à des informations manquantes ou à des manquements, et que la complétude est évaluée sur les activités réellement proposées.

Preuves : vente_seule : n=18, note moyenne 56,46, hono 38,3 ; vente_et_location_ou_gestion : n=93, note moyenne 66,09, hono 73,5 ; Poids Honoraires : 17,9 %

Incertitude : Les activités sont celles saisies par le site ; les critères individuels de toutes les agences ne sont pas fournis.

### A-7 · Le périmètre géographique et professionnel du classement doit être justifié

Catégorie : donnees · nature : hypothese · gravité : majeur · concerne l’éditeur : non

La population rassemble des agences de communes voisines et des métiers différents : transaction traditionnelle, promotion, investissement spécialisé et chasse immobilière. Ce n’est pas une erreur démontrée, mais leur comparaison uniforme, notamment sur les honoraires et les avis, nécessite un périmètre explicite et des règles de non-applicabilité adaptées.

Preuves : classement.ville : Cagnes-sur-Mer ; K&M : « société de promotion et commercialisation immobilière », adresse à Saint-Laurent-du-Var ; TSL : adresse à Tourrettes-sur-Loup ; LMNP Immobilier : investissements en résidences services dans plusieurs régions ; Mon Chasseur Immo : offre dédiée aux acquéreurs

Incertitude : Ces acteurs peuvent légitimement intervenir à Cagnes-sur-Mer ; les règles d’inclusion territoriale et métier ne sont pas fournies.

### A-8 · Les réseaux ont une meilleure note moyenne, sans causalité démontrée

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

Les réseaux devancent les indépendantes de 11,89 points, dont des écarts de 18 points en Honoraires et 27,2 en Information. Une mutualisation des sites et documents pourrait faciliter les critères documentaires. La fixation préalable de la liste limite un risque de sélection opportuniste, mais ne garantit pas une classification exacte.

Preuves : reseau : n=14, note moyenne 74,92, hono 83,5, info 82,7 ; independante : n=97, note moyenne 63,03, hono 65,5, info 55,5 ; groups_definition.reseau : détection par motifs de config/networks.json, liste fixée avant les résultats

Incertitude : La liste et les classifications individuelles ne sont pas fournies ; aucun ajustement à volume ou activités comparables n’est disponible.

### A-9 · Les valeurs manquantes sont traitées par des mécanismes différents

Catégorie : methode · nature : declaration_site · gravité : mineur · concerne l’éditeur : non

Selon le champ, l’absence d’information produit une imputation, une redistribution ou une pénalité technique. Ces choix peuvent donner des notes différentes à performances réelles identiques. Une plateforme incomplète reçoit notamment un âge conventionnel de trois ans sans dates ni profils. Le test I-6 ne change aucun rang ici, ce qui limite son impact observé mais ne valide pas tous les traitements.

Preuves : I-1 : plateformes incomplètes utilisées via leur note globale avec poids fixe de 0,5 par avis ; I-6 : régularité retirée en l’absence de relevé individuel, poids reporté sur qualité et volume ; I-14 : Service calculé sur les seuls problèmes lorsque le critère réponse est retiré ; V-10d : ancienneté inconnue remplacée par 50 ; Barème illisible : forfait de 20/100

Incertitude : Le paquet ne fournit pas les effectifs concernés par chaque mécanisme ni les trois statuts Google détaillés pour chaque agence.

### A-10 · Une donnée d’identification disponible dans le barème n’est pas structurée

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Le numéro 348422833 constitue une piste exploitable pour compléter l’identification et rechercher la date de création. Le statut signifie ici une absence dans les données structurées, pas une absence de publication sur tous les supports. Aucune date d’ancienneté ne peut être inventée à partir de ce seul numéro.

Preuves : registre_entreprises : statut siren_non_publie ; V-10d : immobiliere-villette parmi les anciennetés inconnues ; Barème relu : « RCS Antibes n°348 422 833 »

Incertitude : La présence du numéro dans le document du 01/12 ne prouve pas sa disponibilité lors du relevé initial ; sa correspondance juridique reste à vérifier.

### A-11 · L’ancienneté favorise mécaniquement les sociétés anciennes, mais les jeunes ne sont pas moins bien notées en moyenne

Catégorie : anciennete · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

L’écart moyen du pilier ancienneté, 55,9 points, représente environ 2,12 points de note en faveur des sociétés anciennes. Pourtant, l’écart final entre groupes n’est que de 0,04 point : les sociétés jeunes compensent ailleurs, notamment en Service. Cela contredit une conclusion de désavantage global systématique des agences récentes dans ces données.

Preuves : sans_anciennete : 91 rangs changés, déplacement maximal 8, médian 3, top10_inchanges 9 ; Sociétés de moins de 10 ans : note 67,26, ancienneté 30,8 ; Sociétés de 10 ans et plus : note 67,30, ancienneté 86,7 ; Poids Ancienneté : 3,8 %

Incertitude : Le scénario de retrait n’est pas une démonstration qu’il faudrait supprimer le critère ; les groupes excluent 16 anciennetés inconnues.

### A-12 · L’imputation à 50 de seize anciennetés est neutre seulement par convention

Catégorie : anciennete · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

Les valeurs manquantes concernent 14,4 % du classement. La valeur 50 équivaut à dix ans dans le barème et apporte 1,90 point à la note totale. Elle favorise une société réellement plus jeune et défavorise une société plus ancienne, avec un écart possible de 1,90 point dans chaque sens par rapport aux bornes 0 et 100.

Preuves : V-10d : 16 agences sur 111, valeur 50 ; I-10 : progression proportionnelle de 0 à 20 ans ; Poids Ancienneté : 3,8 %

Incertitude : Les dates réelles sont inconnues ; aucun scénario dédié aux seize imputations n’est fourni.

### A-13 · Les incohérences d’avis partagés restent non résolues

Catégorie : donnees · nature : declaration_site · gravité : mineur · concerne l’éditeur : non

Il s’agit de onze occurrences signalées, pas nécessairement de onze agences ou de onze erreurs établies. Un nombre de partages incorrect peut modifier le volume attribué aux agences. Le zéro du contrôle des doublons déclarés V-6 ne démontre pas l’absence de doublons réels ou de faux rapprochements.

Preuves : V-7 : count 11, huit agences listées ; V-7 : nombre de fiches observées différent du nombre de partages déclaré ; statuts.dedoublonnage : non_verifie ; I-13 : reconnaissance textuelle des doublons et partage par préfixe de texte

Incertitude : Les textes et les occurrences individuelles sont absents ; le périmètre d’export peut expliquer une partie des écarts.

### A-14 · Le rang utilise une note arrondie malgré la formulation « note exacte »

Catégorie : calcul · nature : declaration_site · gravité : mineur · concerne l’éditeur : non

La formulation devrait préciser les arrondis intermédiaires et la précision de classement. Le test fourni montre une conséquence sur 86 notes, soit 77,5 % des agences, mais aucun effet de rang sur ce relevé. Ce dernier résultat limite nettement la gravité pratique de l’écart observé.

Preuves : I-7 : sous-critères et piliers arrondis au dixième, note au centième ; Citation publique rapportée : « Les agences sont rangées selon leur note exacte » ; effet_des_regles_vs_texte_initial.I-7 : 86 notes changées, aucun rang changé

Incertitude : Les notes détaillées et le texte public intégral ne sont pas inclus.

### A-15 · Les statuts documentaires synthétiques sont trop affirmatifs au regard des réserves détaillées

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Il faut distinguer les contradictions encore présentes des précisions déjà publiées. I-4 appelle une exception explicite à la règle générale de dédoublonnage. I-6 n’est pas à lui seul une contradiction : la phrase citée vise les piliers, pas les sous-critères. I-11 laisse une précision utile sur les avis de tous profils et le dernier départage interne. Le paquet ne justifie ni une validation documentaire sans réserve ni l’affirmation que toutes les règles de cette liste seraient actuellement cachées.

Preuves : statuts : texte_documentation complete ; texte_coherence aucune_contradiction_repertoriee ; I-4 : retrait général des doublons opposé au comptage de tous les avis pour la régularité ; I-7 : contradiction sur la « note exacte » ; I-6 : portée du mot « pilier » distincte de celle d’un sous-critère ; Effets I-4, I-6 et I-11 : aucun changement de note ou de rang

Incertitude : La liste contient des formulations initiales, des variantes et des fragments documentant possiblement des corrections ; son état temporel est ambigu.

### A-16 · La moyenne de Nice est une référence externe dont la valeur actuelle n’est pas recalculable ici

Catégorie : methode · nature : non_verifiable · gravité : mineur · concerne l’éditeur : oui

Les notes de Cagnes-sur-Mer dépendent d’une population niçoise différente. Une moyenne par agence donne le même poids à chaque agence, pas à chaque avis. Il manque les données niçoises permettant de vérifier 4,47 et un scénario de référence locale. Le mandat indique que les agences de l’éditeur sont classées à Nice, mais leur présence et leur influence dans l’agrégat exact ne sont pas mesurables ici.

Preuves : resultats_deterministes.recalcul.m_ref : 4,47 ; I-2 : moyenne simple des notes moyennes des agences de Nice, classées ou non ; exemple 4,453 au 15/11/2026 ; Absence des agrégats des agences de Nice dans le paquet

Incertitude : L’écart entre 4,453 et 4,47 peut s’expliquer par les dates ; aucune anomalie de valeur n’est établie.

### A-17 · Port Immo et La Pinède : certains points maximaux nécessitent une qualification

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Port Immo : publication 67/67 confirmée ; payeur 48/48 confirmé par « Mandant (vendeur) » ; complétude 34/34 confirmée comme couverture des prix, mais avec un chevauchement à 130 000 € donnant potentiellement 8 000 € ou 7 800 € ; TTC 30/30 confirmé pour les taux principaux, impossible à confirmer comme exigence couvrant chaque forfait, le garage étant sans mention TTC explicite. La Pinède : publication 67/67, TTC 30/30 pour la vente et complétude 34/34 confirmés ; payeur 48/48 seulement partiellement étayé, car le texte mentionne des mandats acquéreur sans attribuer clairement le payeur du barème par défaut. Ce dernier critère est impossible à trancher sans sa règle exacte.

Preuves : Port Immo : quatre critères au maximum ; tranches ≤ 130 000 € et ≥ 130 000 € ; Port Immo : minimum de 8 000 € dans la première tranche ; « Vente garage forfait 3000 euros » ; La Pinède : quatre critères au maximum ; « Les Mandats de vente dont les honoraires sont à la charge de l’acquéreur apparaîtront en pourcentage sur les publicités »

Incertitude : Les seuils précis de validation de TTC et du payeur ne sont pas fournis.

### A-18 · Cinq dossiers de barèmes restent impossibles à valider complètement

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Agence de Cagnes : l’existence de liens est confirmée, mais le forfait « illisible 20/100 » est impossible à juger sans ouvrir les documents ; aucun des quatre critères ordinaires ne peut être noté sur cette seule page. Lamy et K&M : chacun des quatre zéros publiés est compatible avec la page relue, mais impossible à confirmer à l’échelle du site. LMNP : même conclusion pour ses quatre zéros, renforcée par la troncature. La Résidence : chacun des quatre maximums publiés est impossible à juger faute de contenu exploitable. Une réponse HTTP 200 n’est pas une validation du barème.

Preuves : Agence de Cagnes : liens « Download our transaction fees » et « Download our rental fees », documents non fournis ; Lamy et K&M : textes de pages générales, sans barème ; La Résidence : status contenu_insuffisant, malgré HTTP 200 ; LMNP Immobilier : text_truncated true

Incertitude : Une page sans barème ne démontre pas l’absence de barème sur l’ensemble du site ; les pièces téléchargées et la navigation exhaustive manquent.

### A-19 · Les contrôles de registre ne montrent aucun écart de date parmi les réponses exploitables

Catégorie : anciennete · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Sur 44 dossiers de registre, trente lignes concordent exactement avec la date publiée, dix sont injoignables et quatre sans SIREN structuré. Un échec HTTP n’est pas un écart de date. La règle est cohérente entre agences d’une même société. En revanche, la création de la société ne prouve ni l’âge de l’enseigne ni la continuité de l’équipe locale. Sans date d’enseigne, aucune comparaison « enseigne récente, société ancienne » n’est possible.

Preuves : registre_entreprises.counts : conforme 30, siren_non_publie 4, registre_injoignable 10 ; V-10 : dix groupes de même SIREN ayant la même date ; V-10b : aucune date de lancement d’enseigne sur 111 agences ; V-10c, V-10e, V-10f : aucun cas signalé

Incertitude : Les trente lignes conformes ne correspondent pas à trente sociétés indépendantes ; plusieurs établissements partagent le même SIREN.

### A-20 · Trois petits écarts de décompte sont réels mais restent dans la tolérance annoncée

Catégorie : donnees · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Les écarts unitaires ne contredisent pas le contrôle tolérant. Ils doivent être conservés dans le journal de qualité et peuvent refléter des dates de collecte différentes ou des changements de plateforme. Aucun effet de rang spécifique n’est fourni.

Preuves : V-12a : Chez Soi Google, 10 relevés contre 11 déclarés ; V-12a : Square Habitat Immodvisor, 5 contre 4 ; V-12a : ERA B A Immodvisor, 4 contre 3 ; V-12 : aucun dépassement de la tolérance de 10 % ou 2 avis sur 100 plateformes complètes

Incertitude : Les deux nombres proviennent des exports du site, sans vérification indépendante des plateformes.

### A-21 · Les barèmes de trois agences confirment les quatre appréciations publiées

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Pour chacune des trois agences : publication 67/67 confirmée ; TTC 30/30 confirmé ; payeur 0/48 confirmé par l’absence de désignation vendeur/acquéreur ; complétude 34/34 confirmée au sens usuel d’une grille couvrant les niveaux de prix. Un taux unique avec minimum constitue bien un barème complet sans nécessiter plusieurs tranches. Les conventions de bornes en euros entiers ne doivent pas être confondues avec une vérification juridique exhaustive.

Preuves : Angélique Agency : tableau de tranches jusqu’à une tranche supérieure ouverte, colonnes HT/TTC, aucun payeur de vente ; Delain : tranches 0–60 000 €, 60 001–150 000 €, au-delà ; taux TTC ; aucun payeur ; TSL : taux TTC uniques par catégorie avec minimum, aucun payeur

Incertitude : Confirmation documentaire au 01/12/2026, sans certification rétrospective du 21/11 ni contrôle de légalité ou d’exactitude fiscale.

### A-22 · Six autres barèmes étayent les quatre critères maximaux publiés

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Pour chacune des six agences, publication 67/67, TTC 30/30, payeur 48/48 et complétude 34/34 sont confirmés dans leur principe par les passages disponibles. Chez Soi et les mentions alternatives vendeur/acquéreur ne doivent pas être pénalisées simplement parce que le mandat peut choisir le payeur. Chez Villette, les bornes communes de certaines tranches méritent clarification ; chez Mon Chasseur Immo, la borne littérale de 1 800 001 € mérite précision. Ces réserves ne prouvent pas une absence globale de grille. Le niveau des tarifs, les éventuelles erreurs fiscales et la légalité des clauses ne sont pas validés par ces points documentaires.

Preuves : Chez Soi : titre TTC, tranches < et ≥, charge vendeur avec exception acquéreur ; Villette : Honoraires TTC, grille étendue, vendeur ou acquéreur selon mandat ; L’Agence Privée : TTC, deux tranches principales, vendeur ou acquéreur ; Martinez : toutes taxes comprises, charge vendeur sauf convention, taux et forfaits ; Mon Chasseur Immo : grille TTC, « vous payez » dans une offre acquéreur, bonus de négociation explicité ; Puccetti : taux TTC et forfait, « VENDEUR ou ACQUEREUR selon le type de mandat »

Incertitude : Les mises en page originales ne sont pas visibles ; Mon Chasseur Immo est tronqué et certains tableaux comportent des bornes ou rattachements de lignes à préciser.

### A-23 · Le sommet du classement résiste aux variations de poids fournies

Catégorie : biais · nature : declaration_site · gravité : info · concerne l’éditeur : non

Les résultats soutiennent une certaine robustesse de la composition du top 10 aux variations de poids testées, malgré de nombreux mouvements ailleurs. Cela contredit l’idée d’un sommet entièrement dépendant d’un réglage fin des poids. Cette robustesse ne s’étend pas aux données d’avis non précisés, dont l’exclusion ne conserve que six membres du top 10.

Preuves : Douze scénarios plus20/moins20 : top10_inchanges 10 pour chacun ; hono_moins20 : 73 rangs changés, déplacement maximal 9 ; avis_plus20 et avis_moins20 : 77 rangs changés, déplacement maximal 7 ; Sans ancienneté : top10_inchanges 9

Incertitude : Le code des scénarios et les classements individuels ne sont pas fournis ; un top 10 inchangé ne signifie pas nécessairement un ordre interne inchangé.

### A-24 · Les calculs, la traçabilité et le tirage présentent des garanties rapportées, mais non revérifiées ici

Catégorie : calcul · nature : declaration_site · gravité : info · concerne l’éditeur : oui

Ces éléments constituent des arguments favorables à la reproductibilité et à la traçabilité. Je ne présente toutefois pas les 111 notes comme personnellement recalculées : seul le résultat du contrôle est fourni. Le tirage aléatoire est complété par des sélections d’ancienneté comparables, donc les 44 dossiers ne forment pas tous un échantillon aléatoire simple. Une reproduction arithmétique conforme ne prouve pas la justesse des observations initiales.

Preuves : recalcul : 111 notes conformes, 0 divergente, 0 frontière d’arrondi, 0 rang divergent ; V-15a à V-15e : aucun défaut signalé de journalisation, horodatage, empreinte ou couverture des relectures ; V-13a, V-13b, V-13d, V-13e : aucun changement suspect signalé ; echantillon : instantané engagé, graine, tour drand, vérifications BLS annoncées ; statuts.donnees_primaires : non_verifiees

Incertitude : Les fichiers sources complets, journaux, preuves cryptographiques et résultats agence par agence ne sont pas joints.

### A-25 · L’association avec l’estimation en ligne ne prouve pas que cet outil soit noté

Catégorie : biais · nature : calcul_reproduit · gravité : info · concerne l’éditeur : non

L’écart de 12,15 points est une association, pas la preuve d’une notation cachée de l’estimation en ligne. Il peut traduire une maturité numérique corrélée à d’autres critères. Un désavantage des agences sans site est plausible pour les critères documentaires, mais ne peut être quantifié ici. Le classement ne doit pas non plus être présenté comme un palmarès des honoraires les moins chers, puisque leur niveau n’est pas noté.

Preuves : estimation_en_ligne : n=79, note moyenne 68,03 ; sans_estimation_en_ligne : n=32, note moyenne 55,88 ; Version v6 : estimation en ligne, HTTPS, confidentialité et niveau des honoraires non notés ; groups_definition.outils_numeriques : critère d’estimation exclu du score

Incertitude : Aucun groupe « sans site » ni scénario neutralisant l’ensemble des critères documentaires n’est fourni.

## Points favorables au classement

- Le contrôle déterministe fourni rapporte 111 notes et tous les rangs conformes.
- Les différences avec les variantes textuelles testées ne changent aucun rang dans ce relevé.
- La composition du top 10 résiste aux douze variations de poids de plus ou moins 20 %.
- Les trente lignes de registre exploitables concordent avec les dates publiées ; les sociétés partagées reçoivent une ancienneté cohérente.
- De nombreux points d’honoraires, y compris des zéros pour absence de payeur de vente, sont étayés par les textes.
- Les agences jeunes ne sont pas moins bien notées en moyenne que les anciennes malgré leur désavantage mécanique d’ancienneté.
- Le paquet décrit des garanties de journalisation et un tirage engagé avec aléa public, même si leur exécution n’est pas revérifiée ici.

## Points défavorables au classement

- Les avis au profil non précisé représentent 72,2 % des avis comptés et constituent une source majeure d’instabilité.
- L’éditeur est un concurrent régional des agences évaluées.
- La pénalité d’illisibilité d’Europazur n’est pas soutenue par la relecture exploitable disponible.
- Plusieurs notes maximales de complétude sont fragiles face aux bornes manquantes ou aux textes ambigus.
- Des écarts importants sont associés au volume d’avis, aux réseaux et à la pluralité d’activités.
- Les traitements des données absentes ou techniquement inaccessibles sont hétérogènes.
- Le périmètre territorial et la comparabilité des métiers ne sont pas suffisamment explicités dans le paquet.
- Les données primaires, les classifications d’avis et le dédoublonnage ne sont pas indépendamment validés.

## Instructions suspectes repérées dans les données


## Limites

- Audit limité au paquet fourni, sans consultation des URL ni exécution des programmes cités.
- Les résultats déterministes et contrefactuels sont rapportés, non intégralement reproduits ; seuls les écarts arithmétiques explicitement présentés ont été recalculés.
- Absence des notes individuelles complètes, des textes d’avis, des agrégats niçois, du code intégral et des journaux de lecture.
- Les barèmes ont été relus le 01/12/2026, après les observations de points des 21–22/11 et le relevé du 29/11 ; une modification intermédiaire ne peut être exclue.
- Les règles détaillées de validation de chaque critère d’honoraires ne sont pas fournies ; les distinctions entre présence d’une information, exhaustivité et cohérence peuvent modifier certaines appréciations.
- Les comparaisons de groupes sont descriptives, sans contrôle des facteurs de confusion.
- L’échantillon combine tirage aléatoire et sélection ciblée ; les anomalies ne peuvent être extrapolées directement aux 111 agences.
- Les vérifications de registre concernent des lignes d’agences, parfois rattachées à une même société, et ne renseignent pas la création des enseignes.
- Aucun avantage de classement pour Gestion Cassini ou ImmoVendu dans cette ville ni aucune intention de manipulation n’est démontré.
