# Analyse initiale — IA A

Fournisseur : openai · modèle : gpt-6.1-sol · statut : **ok**
Empreinte du mandat : d3a87e6f16d2f2d0a7df26d932c4c202502c7eaf2d39bfaab59e50c73f3255fe · empreinte de l’entrée : f10397f14b9dbd868605ceeac9898314162cea3e42fb74830d88163289a372a6
Coût : 0.2504 $ (69147 jetons lus, 11214 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

Les résultats sont arithmétiquement cohérents avec les piliers fournis et avec les rapports de recalcul du paquet. Cela ne valide toutefois ni les données primaires ni les classifications : 55,3 % des avis comptés dans le classement général ont un profil non précisé, quatre dédoublonnages divergent et la traçabilité de certaines relectures est insuffisante. Plusieurs notes d’honoraires appellent une correction ou une vérification, tandis que beaucoup d’autres sont confirmées. Le conflit d’intérêts de l’éditeur est réel, mais les résultats comportent aussi des désavantages pour ses agences, notamment l’ancienneté d’ImmoVendu et le gel du critère payeur. En gestion locative, la cinquième place de Gestion Cassini est cohérente dans le groupe des 16 agences « évaluées », sans constituer une cinquième place générale parmi les 357 agences. Aucune preuve suffisante de manipulation intentionnelle n’est apportée.

## Constats

### A-1 · La majorité des avis comptés n’a pas de profil transactionnel confirmé

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

Le classement transactionnel repose majoritairement sur des avis dont l’appartenance au périmètre vente/achat n’est pas établie. La sensibilité est beaucoup plus forte que celle des variantes d’arrondis. L’inclusion ne favorise pas systématiquement l’éditeur : elle pénalise fortement Gestion Cassini dans le scénario fourni, tandis qu’ImmoVendu gagne quatre places à l’exclusion malgré une légère baisse de note.

Preuves : tests_biais.avis_non_precises : 18 341 avis non précisés, tous comptés, sur 33 175 avis comptés ; part publiée 0,553. ; scenario_sans_non_precises : 530 rangs changés, déplacement médian 29, maximum 268 ; 7 membres du top 10 conservés. ; Gestion Cassini : rang 145 → 62 et note 74,41 → 80,57 ; ImmoVendu : rang 29 → 25 et note 85,21 → 85,12.

Incertitude : Les textes et les profils réels des auteurs ne sont pas fournis. Le scénario d’exclusion n’est pas nécessairement plus exact que leur inclusion.

### A-2 · L’éditeur classe deux agences qu’il exploite

Catégorie : conflit_interets · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

Le choix des critères, leur pondération et la qualification des données sont susceptibles d’affecter directement les intérêts économiques de l’éditeur. Ce conflit justifie des contrôles indépendants renforcés ; il ne prouve pas, à lui seul, un favoritisme ou une manipulation.

Preuves : classement.editeur : SARL GESTION CASSINI ; agences_editeur : gestion-cassini et immovendu. ; Les deux agences portent le SIREN 400877866. ; Classement général : ImmoVendu 29e, Gestion Cassini 145e ; gestion locative : Gestion Cassini 5e du groupe évalué.

Incertitude : Le paquet ne permet pas d’évaluer la visibilité de cette relation pour un visiteur ni l’existence d’une validation éditoriale indépendante.

### A-3 · Quatre dédoublonnages divergent du recalcul d’audit

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

La conformité des calculs appliqués aux fichiers ne résout pas une divergence dans la construction de ces fichiers. Les quatre cas doivent être arbitrés sur les textes sources. Tissinié et SAFI sont également présentes dans le comparateur de gestion locative, mais aucun effet sur ce second classement ne peut être déduit sans contrôle propre.

Preuves : Contrôle V-14 : quatre agences présentent un dédoublonnage différent des fichiers publiés. ; V-14.publisher_counts : zéro pour Gestion Cassini et ImmoVendu. ; V-6 : 835 avis déclarés doublons ; textes non publiés.

Incertitude : Les paires d’avis litigieuses, le sens des différences et leurs effets sur les notes ne sont pas fournis.

### A-4 · Les relectures ne sont ni entièrement couvertes ni suffisamment traçables

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

La couverture inégale crée un risque de traitement différencié, puisque les deux agences de l’éditeur ont été couvertes alors que 18 concurrentes ne l’ont pas été. Les deux corrections non retracées bénéficient cependant à des concurrentes, ce qui contredit une lecture exclusivement favorable à l’éditeur. L’absence d’identifiants manquants dans V-15a ne compense pas l’absence de preuves temporelles et textuelles.

Preuves : V-15e : 18 agences ayant un site ne sont pas couvertes par la relecture mentions-final-v3 annoncée générale ; aucune agence de l’éditeur ne manque. ; V-15c : quatre campagnes enregistrées après coup. ; V-15d : 2 119 lectures sans heure ou sans empreinte, dont 1 876 pour mentions-final-v3. ; V-13c : identification de Cimiez Résidences 0 → 11 et carte professionnelle de Cabinet Reynier 0 → 27, sans nouvelle date ni nouvel identifiant.

Incertitude : Ces défauts ne prouvent ni l’absence effective de lecture ni une intention de favoriser l’éditeur. L’effet global sur les notes est inconnu.

### A-5 · Les états de documentation mélangent précisions actuelles et écarts historiques

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

Les précisions documentées dans le paquet ne doivent pas être présentées automatiquement comme des règles encore cachées. Inversement, le statut synthétique « aucune contradiction » ne suffit pas à résoudre les citations opposées. Il faut publier une version consolidée et dater les corrections. La règle de régularité avantage ImmoVendu de quatre places par rapport à la variante initiale, mais laisse Gestion Cassini et les dix premiers inchangés.

Preuves : statuts : texte_documentation=complete, texte_coherence=aucune_contradiction_repertoriee, texte_historique=ecarts_anterieurs. ; I-4 conserve à la fois « ne compte qu’une fois » et la précision selon laquelle la régularité compte tous les avis. ; I-7 oppose « selon leur note exacte » au classement sur la note arrondie au centième. ; effet_des_regles_vs_texte_initial.ensemble : 432 notes et 269 rangs changés ; maximum 28 places ; ImmoVendu 29e → 33e.

Incertitude : Le texte public intégral et ses versions datées ne sont pas fournis ; on ne peut établir quelles formulations contradictoires coexistent encore en ligne.

### A-6 · Les données manquantes reçoivent des traitements hétérogènes qui affectent les rangs

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

Une absence peut entraîner une imputation, une redistribution, une note faible fixe ou un retrait de critère. Ces solutions n’ont pas la même signification et peuvent avantager une agence par rapport à une mauvaise observation réelle, ou la pénaliser par rapport à une bonne. Le poids fixe des avis agrégés assimile notamment une ancienneté inconnue à celle d’un avis de trois ans. La règle concernant un sous-critère ne contredit pas automatiquement l’interdiction de redistribution d’un pilier entier.

Preuves : I-1 : plateformes incomplètes comptées à leur note globale avec poids fixe 0,5, sans date ni profil. ; I-6 : redistribution du poids de la régularité quand aucun avis individuel n’est relevé. ; Variante I-6 : 22 notes et 208 rangs changés, maximum 28 places ; rangs de l’éditeur inchangés. ; V-10d : 16 anciennetés absentes remplacées par 50. ; Quatre barèmes de l’échantillon portent une valeur fixe 20/100 pour illisibilité.

Incertitude : Les effets isolés de chaque type de donnée manquante et le détail des trois critères non applicables de chaque agence de l’éditeur ne sont pas fournis.

### A-7 · L’ancienneté favorise les sociétés anciennes, mais l’exception ImmoVendu est défavorable à l’éditeur

Catégorie : anciennete · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : oui

À autres piliers constants, noter ImmoVendu depuis la société de 1995 donnerait 100 au lieu de 12,5, soit environ 3,33 points supplémentaires de note. L’exception déclarée ne lui procure donc pas un bonus : elle la pénalise. En revanche, comparer l’âge des sociétés ne mesure pas uniformément l’expérience des enseignes. La variante « depuis enseigne » n’est pas un test concurrentiel général : elle ne couvre qu’ImmoVendu et change sa note de 0,07 sans modifier son rang.

Preuves : V-10f : même SIREN, dates notées 1995-05-02 pour Gestion Cassini et 2024-05-01 pour ImmoVendu. ; Piliers ancienneté : 100 et 12,5 ; poids 3,8 %. ; Sans ancienneté : Gestion Cassini 145e → 159e ; ImmoVendu 29e → 17e ; 524 rangs changés. ; V-10b : lancement d’enseigne relevé pour une seule agence sur 539, ImmoVendu.

Incertitude : La date exacte de dépôt de marque et les dates de lancement des concurrentes ne sont pas vérifiables avec le paquet.

### A-8 · Gestion locative : la cinquième place dépend d’un groupe représentant 4,5 % des agences

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : oui

Le groupe évalué représente 16/357, soit 4,48 % du périmètre. En fusionnant uniquement les notes des deux groupes renseignés, Gestion Cassini serait neuvième plutôt que cinquième. La séparation est néanmoins justifiée par une exigence explicite de profondeur et de durée : MIDEM a 10 avis sur 2 semestres, Agence du port 7 avis, Groupe Nice Transactions 15 avis sur 1 semestre et Laforêt Madeleine 2 avis. Il s’agit d’un avantage de présentation conditionnel, pas d’une erreur de groupe démontrée.

Preuves : 357 agences : 16 évaluées, 164 peu évaluées, 177 avec données insuffisantes. ; Seuils : au moins 15 avis sur au moins 3 semestres. ; Quatre agences peu évaluées ont une note supérieure à 77,88 : MIDEM 83,67 ; Agence du port 79,41 ; Groupe Nice Transactions 78,85 ; Laforêt Madeleine 78,31. ; Gestion Cassini : 147 avis, 4 semestres, rang 5 du groupe évalué.

Incertitude : Les 177 agences aux données insuffisantes ne sont pas détaillées ; la comparaison de notes ne remplace pas une comparaison de fiabilité statistique.

### A-9 · Gestion locative : la proportion d’avis de bailleurs non confirmés n’est pas mesurable

Catégorie : donnees · nature : non_verifiable · gravité : majeur · concerne l’éditeur : oui

La promesse d’un classement fondé sur les seuls avis de bailleurs ne peut être validée indépendamment. Une éventuelle requalification pourrait modifier les scores et le franchissement des seuils de groupe. Les 55,3 % d’avis non précisés du classement transactionnel ne doivent surtout pas être transposés au comparateur de gestion.

Preuves : comparateur_gestion.limites : qualification bailleur, dédoublonnage et lectures repris tels que publiés ; textes des avis non publiés. ; Aucun décompte séparant bailleurs confirmés et non confirmés n’est fourni. ; Gestion Cassini : 147 avis comptés sur 4 semestres.

Incertitude : Ni la proportion d’avis non confirmés ni leur répartition par agence et semestre ne peuvent être calculées.

### A-10 · Des zéros d’honoraires sont contredits par les pages relues, sous réserve du périmètre vente

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

AAgestion : le zéro « Barème publié » est contredit si tout barème immobilier est recevable, mais impossible à juger s’il faut un barème de vente ; le zéro TTC est pareillement contredit au sens général, sans preuve de TTC en vente ; le zéro payeur vendeur/acquéreur est confirmé par l’absence de cette indication ; le zéro complétude des tranches de vente est confirmé par l’absence de barème de vente. Roseland : le zéro publication est contredit par un barème de transaction présent ; le zéro TTC est contredit pour au moins certains tarifs, sans confirmation générale des taux de vente ; le zéro payeur vente est confirmé ; le zéro complétude n’est pas contredit, faute de barème résidentiel clairement identifiable et complet.

Preuves : AAgestion : quatre critères à zéro ; PDF intitulé « BARÊME DES HONORAIRES DE GESTION LOCATIVE », « Tarifs TTC applicables au 01/01/2026 ». ; Roseland : quatre critères à zéro ; page contenant des taux de vente de locaux commerciaux et terrains, des montants TTC et des tarifs de location et gestion. ; Relectures du 01/12/2026 ; observations publiées du 12/11/2026.

Incertitude : Les textes de décembre ne prouvent pas leur contenu au 12 novembre. Le périmètre exact du critère « Barème publié » doit être explicité.

### A-11 · Plusieurs barèmes déclarés complets présentent des trous explicites

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

D’après les textes fournis, les 34 points de complétude sont contredits pour ces quatre agences. La publication est confirmée pour les quatre. Le zéro payeur vente est confirmé pour les quatre : les mentions bailleur/locataire ne suffisent pas. Chez SAS Reutter, les taux de vente portent TTC, ce qui confirme ce critère pour les pourcentages, mais le forfait de 5 000 € n’est pas explicitement qualifié ; la confirmation TTC intégrale reste donc réservée.

Preuves : Auguste : passages de 35 000 à 36 000 €, puis de 150 000 à 151 000 €. ; Amandola : « jusqu’à 100 000 », puis « de 101 000 à 150 000 », puis « de 151 001 à 250 000 ». ; Home On Riviera : première tranche commençant à 10 000 €. ; SAS Reutter : « inférieur à 50 000 € », puis « de 50 001 € à 75 000 € ». ; Les quatre agences reçoivent 34/34 pour toutes les tranches.

Incertitude : Une perte de symboles lors de l’extraction est possible ; les originaux visuels et les versions de novembre doivent être contrôlés avant correction.

### A-12 · Le gel du payeur pénalise les deux agences de l’éditeur malgré une phrase désormais présente

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

Pour les deux agences, publication, TTC et couverture des prix par taux assortis de minimums sont confirmés par le texte. Le zéro payeur est contredit par le texte actuel, mais expliqué par un gel historique déclaré : ce n’est pas la preuve d’une erreur à la date initiale. Les 48 points bruts non accordés correspondent à environ 4,8 points de note générale. Cette règle est défavorable à l’éditeur ; il faut vérifier qu’une politique temporelle comparable s’applique aux concurrentes.

Preuves : Les deux textes relus portent « Honoraires à la charge du VENDEUR ou de l’ACQUEREUR en fonction du mandat de vente ». ; Critère publié à 0/48 avec mention d’un ajout après le 12/11/2026 et d’une prise en compte en janvier 2027. ; Pour chacune : publication 67/67, TTC 30/30, complétude 34/34 ; pilier honoraires 73,2.

Incertitude : Le contenu historique avant ajout n’est pas archivé dans le paquet ; le motif temporel du gel reste une déclaration du site.

### A-13 · Des critères d’honoraires sont confirmés chez de nombreuses concurrentes

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Publication/TTC/payeur/complétude : les quatre maxima sont confirmés pour Capitole, Côté Ouest, Gairaut, Giletta et Tetra Finance. Belgravia et Engel & Völkers : publication, TTC et payeur confirmés ; complétude impossible à confirmer littéralement à certaines frontières, notamment « au-delà de 300 001 » et « plus de 200 001 ». Miramar : quatre critères confirmés, avec chevauchement à 50 000 € plutôt qu’un manque de tranche. Groupe Nice Transactions : publication, TTC et payeur confirmés ; complétude impossible à juger sûrement dans l’extraction désordonnée. Bogalet, De Portu et Vincent Bosse : publication, TTC et complétude confirmés ; zéro payeur confirmé. Ces dernières agences illustrent un traitement comparable à celui des agences de l’éditeur avant ajout de leur phrase.

Preuves : Capitole : 5 % TTC, forfait sous 150 000 €, charge vendeur. ; Côté Ouest : tranches dès zéro, honoraires TTC, charge vendeur. ; Gairaut : taux TTC par mandat, forfaits et payeur explicite ; Tetra : vente > 0 €, 6 % TTC, charge vendeur. ; Bogalet, De Portu et Vincent Bosse : barème de vente présent, taux TTC, aucune indication vendeur/acquéreur.

Incertitude : Confirmation sur les textes relus, non sur les versions historiques ; quelques frontières de tranches sont ambiguës.

### A-14 · Le critère TTC doit distinguer les honoraires de vente de ceux de location

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Si le critère porte sur la vente, les zéros TTC d’Auguste, MIDEM, Resid’Immo et Home On Riviera sont confirmés par le texte, et non contredits par des mentions TTC réservées à la location. Le maximum TTC d’Amandola est confirmé par son en-tête général. MIDEM et Resid’Immo : publication confirmée, payeur confirmé respectivement à 48 et 0 ; complétude impossible à confirmer littéralement aux limites « > 450 001 » et « > 250 001 ». Chez Auguste, aucune mention vendeur/acquéreur ne justifie un bonus payeur.

Preuves : Auguste, MIDEM et Resid’Immo : TTC explicite en location, mais absent des tableaux de vente. ; Home On Riviera : pourcentages de vente sans mention TTC. ; Amandola : en-tête général « TARIFICATIONS TTC (TVA 20 %) ».

Incertitude : Le texte intégral de la règle d’attribution des points TTC n’est pas fourni.

### A-15 · Une extraction sans tarifs ne permet pas de valider ou d’invalider les points publiés

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Pour Reynier, Cimiez, Étude Lotte, Prestige et M.A.V., chacun des quatre critères est impossible à juger sur l’extraction seule, y compris les zéros publiés. Même conclusion pour les quatre critères de Lafage Promenade, Rivoli, Mon Réseau et Nice Carré d’Or. Pour Abyla, Aparté, Bellevue et Cote Sea, la difficulté d’extraction est corroborée, mais la validité intrinsèque du forfait 20/100 ne l’est pas ; les critères individuels restent impossibles à juger. Pour Aifel, Antares et Home Gestion Service, les quatre zéros sont compatibles avec la page reçue mais impossibles à confirmer à l’échelle du site. Clemenceau, Deger et Daubry n’ont ni URL exploitable ni points à confronter. Une relecture visuelle est nécessaire, avec la même exigence pour toutes les agences.

Preuves : Abyla, Aparté, Bellevue et Cote Sea : valeur fixe 20/100 ; extractions sans tarifs exploitables. ; Reynier, Cimiez et M.A.V. : maxima publiés mais texte extrait sans barème chiffré. ; Étude Lotte et Immobilière Prestige : extractions sans tarifs malgré des points détaillés. ; Lafage Promenade et Rivoli : échec de lecture ; Mon Réseau et Nice Carré d’Or : contenu insuffisant. ; Aifel, Antares et Home Gestion Service : seule une page d’accueil est fournie.

Incertitude : Les tarifs peuvent être dans une image, une pièce jointe, une iframe ou une autre page ; les extractions ne représentent pas nécessairement tout le site.

### A-16 · Le payeur de Lafage Horeca n’est pas identifié sans ambiguïté

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Publication et TTC sont confirmés. Les 48 points de payeur sont impossibles à confirmer : « mandant » ne désigne pas explicitement vendeur ou acquéreur. Les 34 points de complétude sont contredits par les trous de tranches du texte fourni, notamment autour de 100 000 € et entre 500 000 et 501 000 €. L’interprétation doit être aussi stricte que pour les autres agences.

Preuves : Texte : rémunération « payable comptant par le mandant en cas d’acquisition ». ; Points : publication 67, TTC 30, payeur 48, complétude 34. ; Tranches : inférieur à 100 000 €, puis de 101 000 à 500 000 €, puis de 501 000 à 1 000 000 €.

Incertitude : Le mandant peut être vendeur ou acquéreur selon le mandat ; des conventions absentes du texte pourraient préciser le cas.

### A-17 · La méthode mesure aussi le volume et la visibilité documentaire, pas seulement la qualité du service

Catégorie : biais · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

L’écart grand/petit volume atteint 26,17 points et l’écart réseaux/indépendantes 11,86 points. La transparence des honoraires ne mesure pas leur niveau, explicitement non noté. La présence d’une estimation en ligne n’est pas une cause directe démontrée du score puisqu’elle ne rapporte pas de points. Les variations de poids de ±20 % déplacent de nombreuses agences, mais préservent les dix premiers dans tous les tests fournis.

Preuves : Poids : avis 43,6 %, service 19,9 %, honoraires 17,9 %, conformité 10,1 %, information 4,7 %, ancienneté 3,8 %. ; Grand volume : note moyenne 73,08 ; petit volume : 46,91. ; Réseaux : 71,61 ; indépendantes : 59,75. ; Estimation en ligne non notée ; groupes avec/sans estimation : 68,21 contre 57,69.

Incertitude : Ces différences de groupes sont corrélationnelles ; elles n’isolent pas l’effet causal de la méthode et peuvent refléter de vraies différences.

### A-18 · L’avantage des agences de l’éditeur n’est pas uniforme face à leurs voisines

Catégorie : biais · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

Les agences de l’éditeur bénéficient surtout des piliers information et avis, mais sont en retrait sur honoraires, service, ancienneté et légèrement conformité. Leur moyenne est inférieure de 0,07 à celle de leurs voisines. Cela n’annule pas le conflit d’intérêts, mais ne soutient pas une hypothèse de maximisation systématique de tous leurs critères.

Preuves : Groupe éditeur : note moyenne 79,81 ; 20 voisines : 79,88. ; Information : 100 contre 55,5 ; avis : 86,2 contre 81,8. ; Honoraires : 73,2 contre 85,4 ; service : 85,2 contre 88,4 ; ancienneté : 56,2 contre 84,5. ; Conformité : 53 contre 54,4.

Incertitude : Les voisines sont sélectionnées par proximité du résultat ; ce n’est pas un groupe témoin indépendant. Deux agences ne permettent pas une inférence statistique robuste.

### A-19 · Les dates du registre ne révèlent pas d’erreur démontrée, mais ne datent pas les enseignes

Catégorie : anciennete · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

Aucun écart de date sociale n’est signalé parmi les 88 lignes comparables. Une erreur HTTP n’est pas une discordance de date et certaines vérifications peuvent être mutualisées par SIREN. Pour ImmoVendu, 1995 est bien la date de la société, tandis que 2024 est la date retenue exceptionnellement pour noter l’enseigne : ce ne sont pas deux affirmations incompatibles sur le même événement. Les 88 lignes ne correspondent pas à 88 sociétés indépendantes ni à une vérification des 539 agences.

Preuves : registre_entreprises.counts : 88 conformes, 63 registre_injoignable, 1 siren_non_publie, soit 152 lignes. ; Gestion Cassini et ImmoVendu : création sociale publiée et registre au 1995-05-02. ; Cabinet Cordier : registre injoignable pour une fiche ; autre fiche du même SIREN conforme au 1994-06-17. ; V-10 : 44 groupes de sociétés communes.

Incertitude : Les réponses API ne sont pas consultées indépendamment ici ; plusieurs observations concernent les mêmes sociétés.

### A-20 · Des anomalies d’échelle et de partage d’avis restent à arbitrer

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

Il faut contrôler la conversion d’échelle et expliquer les divergences de partage avant de conclure à des erreurs. Les anomalies concernent concurrentes et agences de l’éditeur. Les petits écarts de décompte, de un à trois avis, sont un signal de synchronisation à documenter mais pas une incohérence majeure au regard de la tolérance annoncée.

Preuves : V-4b : 19 avis sous 1/5, dont 9 comptés ; échelle Opinion System à vérifier. ; V-7 : 185 cas où le partage déclaré ne correspond pas au nombre de fiches de l’export ; les deux agences de l’éditeur sont concernées. ; V-6.publisher_counts : Gestion Cassini 0 doublon déclaré, ImmoVendu 21. ; V-12a : 16 plateformes avec petits écarts de décompte ; V-12 : aucun dépassement de la tolérance sur 519 plateformes complètes.

Incertitude : Une note inférieure à 1 n’est pas nécessairement invalide sans connaître l’échelle source ; les textes nécessaires au contrôle du partage sont absents.

### A-21 · Gestion locative : Gestion Cassini combine un volume solide et des faiblesses documentaires

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : oui

Gestion Cassini possède le troisième plus grand nombre d’avis des 16 agences évaluées, derrière les deux fiches Citya ; elle dépasse donc largement le seuil de 15. Face à Roseland, son bonus information de 4 points de note compense notamment environ 1,55 point perdu en service et 1,51 en mentions légales, pour un avantage final de 1,07. La cinquième place ne signifie donc ni cinquième meilleur service ni cinquième meilleur avis. Les faibles scores documentaires de Cassini montrent aussi que le comparateur ne lui accorde pas tous les maxima.

Preuves : Gestion Cassini : avis 83,4 ; service 69,5 ; transparence 70 ; mentions légales 54,5 ; information et ancienneté 100. ; Roseland : service 79,2 ; mentions 68,2 ; information 50 ; note 76,81 contre 77,88. ; Agence Privilège : avis 94,3 et service 90, mais note 76,18. ; Citya Dalbera : 281 avis contre 147 pour Gestion Cassini, mais note 59,02.

Incertitude : Ces comparaisons utilisent les piliers publiés sans validation des lectures ni des qualifications d’avis.

### A-22 · Le domaine du paquet diffère de celui du mandat et des liens méthodologiques

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

Cette différence peut correspondre à une migration légitime, mais l’identité des versions auditées doit être explicitée. Les conclusions portent sur le paquet du relevé du 29/11/2026, pas sur une vérification de l’état présent de chacun des domaines.

Preuves : Mandat : meilleure-agence-nice.fr. ; classement.site et fiches : meilleures-agences-immo-cotedazur.fr. ; Méthode générale : meilleure-agence-nice.fr/methode/details/ ; méthode gestion : domaine cotedazur.

Incertitude : Aucune donnée de redirection ou de migration de domaine n’est fournie.

### A-23 · Le suivi historique ne montre pas de suppression ou de retouche d’avis chez l’éditeur

Catégorie : donnees · nature : fait_verifie · gravité : info · concerne l’éditeur : oui

Ces contrôles apportent un argument favorable : le paquet ne montre pas de nettoyage sélectif des avis des agences de l’éditeur sur l’intervalle observé. Les six avis sortis avec une agence retirée doivent être distingués de suppressions d’avis sur une agence toujours classée.

Preuves : V-13a, V-13b et V-13d : zéro apparition rétrodatée, disparition ou modification signalée. ; V-13e : deux agences retirées ; six avis sortent avec Icade, zéro avec AXO. ; Compteurs éditeur : zéro dans ces contrôles.

Incertitude : Le suivi dépend du relevé précédent et des champs exportés ; il ne couvre pas d’éventuelles altérations antérieures ou non exportées.

### A-24 · Les deux notes générales de l’éditeur sont reproduites par la somme pondérée

Catégorie : calcul · nature : calcul_reproduit · gravité : info · concerne l’éditeur : oui

Aucune erreur arithmétique n’est identifiée sur ces deux notes. Les nombres de critères totalisent également 19. La conformité du calcul ne constitue pas une validation des avis, des points attribués ni du choix des poids.

Preuves : Somme des poids : 43,6 + 19,9 + 17,9 + 10,1 + 4,7 + 3,8 = 100. ; Gestion Cassini : 77,6×0,436 + 73,2×0,199 + 73,2×0,179 + 43,6×0,101 + 100×0,047 + 100×0,038 = 74,4068 → 74,41. ; ImmoVendu : 94,7×0,436 + 97,2×0,199 + 73,2×0,179 + 62,4×0,101 + 100×0,047 + 12,5×0,038 = 85,2122 → 85,21. ; Rapport fourni : 539/539 notes conformes, zéro rang divergent, zéro frontière d’arrondi.

Incertitude : Seules les deux sommes pondérées sont recalculables ici à partir des piliers individuels complets ; la conformité des 539 agences repose sur le rapport fourni.

### A-25 · Gestion locative : calcul, ordre affiché et seuils fournis sont cohérents

Catégorie : calcul · nature : calcul_reproduit · gravité : info · concerne l’éditeur : oui

La note de Cassini est reproduite et l’ordre décroissant des 16 agences évaluées est cohérent. Les agences peu évaluées présentées ne satisfont pas simultanément les deux seuils. La distinction entre volume et étalement temporel est donc effectivement appliquée dans les exemples. La moyenne de référence ne peut pas être reconstruite à partir des seules lignes sélectionnées.

Preuves : Poids G1.2 : 43 + 16 + 17 + 11 + 8 + 5 = 100. ; Gestion Cassini : 83,4×0,43 + 69,5×0,16 + 70×0,17 + 54,5×0,11 + 100×0,08 + 100×0,05 = 77,877 → 77,88. ; Recalcul fourni : 357 agences, aucune divergence ; moyenne de référence publiée et recalculée 4,535. ; Les 16 évaluées ont au moins 15 avis et 3 semestres ; Groupe Nice Transactions reste peu évalué avec 15 avis mais 1 semestre.

Incertitude : Le texte méthodologique intégral, les avis individuels et les 357 lignes détaillées ne sont pas fournis ; l’ordre final entre notes égales ne peut être entièrement contrôlé.

## Points favorables au classement

- Les sommes pondérées des deux agences de l’éditeur et de Gestion Cassini en gestion locative sont reproduites ; les rapports fournis ne signalent aucune divergence arithmétique globale.
- De nombreux critères d’honoraires de concurrentes sont confirmés ; les absences de payeur en vente sont souvent traitées de manière cohérente.
- L’exception d’ancienneté d’ImmoVendu et le gel du payeur des deux agences de l’éditeur leur sont défavorables.
- Les agences de l’éditeur ne dominent pas leurs voisines sur tous les piliers et n’ont pas une meilleure note moyenne.
- Les dix premiers du classement général résistent à tous les tests de variation de poids de ±20 % fournis.
- Le suivi historique fourni ne révèle pas de suppression ou de modification sélective d’avis chez l’éditeur.
- La séparation des groupes de gestion locative protège contre une assimilation de quelques avis récents à une expérience statistique durable.

## Points défavorables au classement

- Conflit d’intérêts structurel entre éditeur et agences classées, sans validation indépendante des données primaires démontrée.
- 55,3 % des avis transactionnels comptés ont un profil non précisé ; leur exclusion modifie 530 rangs.
- Quatre dédoublonnages divergent et plusieurs règles de partage restent invérifiables.
- Relectures incomplètes, inscriptions a posteriori et modifications de points insuffisamment retracées.
- Plusieurs barèmes récompensés comme complets comportent des trous de tranches dans les textes fournis.
- Traitements hétérogènes des données manquantes et dépendance aux capacités d’extraction de l’outil.
- La cinquième place de Cassini en gestion locative est propre à un groupe de 16 agences, non à l’ensemble des 357.
- La proportion d’avis dont la qualité de bailleur n’est pas confirmée n’est pas fournie et ne peut pas être auditée.

## Instructions suspectes repérées dans les données


## Limites

- Audit limité au paquet transmis : aucun accès indépendant aux sites, registres, fichiers sources, pièces jointes ou dépôts n’a été effectué.
- Les résultats déterministes et contrefactuels sont exploités comme éléments fournis, sans nouvelle exécution de leurs programmes.
- Les textes des avis ne sont pas publiés : qualification, problèmes signalés, dédoublonnage et partage ne peuvent être arbitrés sur pièces.
- Les relectures de barèmes datent du 01/12/2026, après les observations de novembre ; un écart actuel ne prouve pas une erreur historique.
- Les extractions peuvent omettre images, PDF liés, tableaux ou contenu dynamique ; absence de texte extrait ne signifie pas absence de barème.
- Les critères d’honoraires sont interprétés prioritairement dans leur périmètre vente lorsque leur libellé mentionne vendeur/acquéreur ou tranches de prix ; l’ambiguïté de ce périmètre est signalée.
- Les textes méthodologiques intégraux et leurs versions datées ne sont pas joints ; les contradictions historiques ne sont pas automatiquement des contradictions actuelles.
- L’échantillon mélange tirage aléatoire, voisines et sociétés comparables ; ses anomalies ne peuvent pas être extrapolées directement aux 539 agences.
- Les indications de tirage drand, signatures et engagement du relevé sont déclarées dans le paquet, sans revérification cryptographique ici.
- Aucune preuve suffisante ne permet de conclure à une manipulation intentionnelle ; plusieurs observations sont au contraire défavorables aux agences de l’éditeur.
