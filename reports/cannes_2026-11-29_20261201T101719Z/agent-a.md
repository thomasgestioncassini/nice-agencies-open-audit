# Analyse initiale — IA A

Fournisseur : openai · modèle : gpt-6.1-sol · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : 28efe5fc007c6529e4dbd38c5e107890bed0e35bd7aaefed4027a76af4f05cf4
Coût : 0.1681 $ (34826 jetons lus, 9844 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

Le recalcul fourni annonce 237 notes et rangs conformes, mais cette cohérence informatique ne valide ni les données primaires ni la pertinence du classement. Les principaux risques concernent les 8 098 avis de profil non précisé, des sources apparemment mal attribuées, des barèmes lisibles classés comme illisibles et deux appréciations d'honoraires contredites par les textes relus. Le classement est aussi sensible aux pondérations et aux règles de traitement des données manquantes. L'éditeur est un concurrent des agences classées, sans agence directement classée à Cannes. Aucun élément fourni ne suffit à établir une manipulation intentionnelle. Les relectures de décembre ne permettent pas, seules, de prouver l'état des pages observées en novembre.

## Constats

### A-1 · La majorité des avis comptés n'a pas de profil transactionnel identifié

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Les avis non précisés représentent environ 71,2 % des avis comptés. Leur admission ne prouve pas qu'ils concernent tous la vente ou l'achat. Inversement, les exclure systématiquement éliminerait aussi des avis transactionnels authentiques. La forte sensibilité au scénario d'exclusion révèle une incertitude majeure sur le périmètre effectivement mesuré, sans établir que ce scénario serait la bonne correction.

Preuves : tests_biais.avis_non_precises : 8 098 avis non précisés, tous comptés, sur 11 366 avis comptés ; aucun exclu faute de profil. ; scenario_sans_non_precises : 231 rangs changés, déplacement médian 16, maximum 122 ; 6 membres du top 10 conservés.

Incertitude : Les textes et profils individuels ne sont pas fournis. Le scénario est fourni, non réexécuté dans cet audit.

### A-2 · L'éditeur reste économiquement intéressé au classement de Cannes

Catégorie : conflit_interets · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

L'absence des deux agences de l'éditeur dans ce classement exclut ici un avantage direct de rang observable. Elle ne supprime pas le conflit structurel d'un professionnel évaluant des concurrents. Les résultats ne démontrent cependant ni intervention intéressée sur une agence précise ni manipulation intentionnelle.

Preuves : classement.editeur : SARL GESTION CASSINI. ; classement.agences_editeur : gestion-cassini et immovendu. ; agences_editeur : objet vide ; tests_biais.groups.editeur.n : 0.

Incertitude : La visibilité effective de ce conflit pour les lecteurs et les procédures de séparation éditoriale ne sont pas documentées.

### A-3 · Plusieurs sources présentent des problèmes d'identité ou de périmètre

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Le document Home Clefs ne permet pas d'évaluer les honoraires de vente d'une agence cannoise. La fiche de Valérie Tocanier semble utiliser une source d'agence collective alors que la personne est présentée comme conseillère au sein d'ERA CP, également classée. Pour Heracl, l'écart de SIREN doit être résolu avant de rapprocher barème et ancienneté. Ces anomalies peuvent contaminer plusieurs critères, sans que leur effet individuel sur les notes soit chiffrable.

Preuves : home-clefs-properties : dolcevita_fees.pdf décrit Dolce Vita Limited, société anglaise 09109097, une adresse à Londres et des prestations locatives en livres sterling. ; valerie-tocanier-immobilier : la page relue est intitulée ERA CP IMMOBILIER ; Valérie TOCANIER y figure comme conseillère transaction, agent commercial RSAC883411639. ; heracl-immo : registre_entreprises utilise le SIREN 817909450, tandis que le barème relu affiche RCS et SIRET commençant par 750687725.

Incertitude : Des changements d'exploitant, affiliations ou documents anciens sont possibles ; aucun historique juridique ne permet de les départager.

### A-4 · Deux barèmes réputés illisibles contiennent des informations exploitables

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

La classification substantielle « illisible » est contredite par les textes désormais disponibles, sans preuve que l'outil initial pouvait les lire. Marclé : publication, TTC et mention vendeur/acquéreur sont confirmés par le contenu ; un taux général couvre nominalement les prix d'habitation. Heracl : publication et TTC sont confirmés ; le payeur de vente n'est pas explicitement identifié comme vendeur ou acquéreur, et les intervalles 100 000–101 000 € et 700 000–701 000 € comportent des lacunes. Les quatre scores ordinaires ne sont pas fournis pour ces deux agences : aucun total corrigé exact ne peut être attribué.

Preuves : Marclé : valeur publiée fixe 20/100 pour barème illisible ; relecture PDF du 01/12/2026, status lu, text_truncated false. ; Marclé : « 6 % TTC », minimum « 10 000 € TTC », « à charge vendeur ou acquéreur selon accord ». ; Heracl : valeur publiée fixe 20/100 pour barème illisible ; relecture complète indiquant des taux de 7 %, 6 %, 5 % et 4 %, ainsi que des mentions TTC.

Incertitude : Les observations initiales datent du 21/11/2026. L'identité des fichiers entre ces dates n'est pas établie ; la capacité de l'outil initial ne peut pas être reconstituée.

### A-5 · Deux crédits d'honoraires sont contredits dans le périmètre vente

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Mellone & Gastaldi : Barème publié 67/67 confirmé ; Montants TTC 30/30 confirmé ; Payeur vendeur/acquéreur 48/48 contredit ; Complétude 34/34 confirmée au sens de couverture nominale des prix, malgré des formulations et bornes à clarifier. Croix des Gardes : Publication 67/67 confirmée ; TTC 30/30 contredit pour les ventes ; Payeur 0/48 confirmé par l'absence de vendeur/acquéreur ; Complétude 34/34 compatible avec une couverture nominale, mais le seuil de 1 000 000 € figure dans deux lignes. Des mentions locatives ne doivent pas valider un critère de vente.

Preuves : Mellone & Gastaldi : Payeur indiqué 48/48 ; le texte complet désigne propriétaire et locataire uniquement dans la section location. ; Croix des Gardes : Montants TTC 30/30 ; la mention « 13 € TTC/m² » concerne uniquement la location.

Incertitude : Conclusion fondée sur les textes extraits et relus le 01/12/2026, pas sur les fichiers effectivement lus en novembre.

### A-6 · Les données manquantes et les plateformes incomplètes modifient la métrique

Catégorie : methode · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Une note agrégée sans dates ni profils n'offre pas la même information qu'un relevé individuel. L'absence de régularité n'est pas neutre : elle change les poids effectifs. Ces conventions peuvent avantager ou désavantager une agence selon sa note globale, son volume et sa régularité réelle. Le sens de l'effet n'est pas déductible pour chaque agence et aucun avantage ciblé n'est établi.

Preuves : I-1 : plateformes non relevées intégralement comptées par note globale, avec poids fixe 0,5 par avis, sans profil ni date. ; I-6 : régularité retirée et poids redistribué si aucun avis n'a été relevé individuellement. ; effet_des_regles_vs_texte_initial.I-6 : 2 notes et 11 rangs changés ; déplacement maximal 8 ; top 10 inchangé.

Incertitude : Les agences concernées et le détail des plateformes incomplètes ne sont pas fournis. Les effets portent sur une variante de texte initial, pas nécessairement sur une correction de la version courante.

### A-7 · Les positions dépendent sensiblement des choix de pondération

Catégorie : biais · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Les rangs intermédiaires ne doivent pas être présentés comme des mesures précises et indépendantes de choix normatifs. Le haut du classement est néanmoins plus robuste : les variantes fournies conservent entre 8 et 10 membres du top 10. Cette robustesse partielle contredit l'idée d'un classement entièrement arbitraire, sans valider les pondérations choisies.

Preuves : avis_plus20 : 197 rangs changés, déplacement maximal 22, médian 3 ; 9 membres du top 10 conservés. ; avis_moins20 : 209 rangs changés, déplacement maximal 23 ; 8 membres du top 10 conservés. ; hono_moins20 : 193 rangs changés, déplacement médian 5, maximal 19 ; top 10 inchangé. ; sans_anciennete : 221 rangs changés, déplacement maximal 19 ; 8 membres du top 10 conservés.

Incertitude : Les variantes de pondération sont fournies sans résultats individuels ni détail de leur renormalisation.

### A-8 · Le contrôle informatique ne couvre pas les principales classifications primaires

Catégorie : donnees · nature : non_verifiable · gravité : majeur · concerne l’éditeur : non

Il est impossible de mesurer ici les faux positifs et faux négatifs de profil d'auteur, de problème signalé, de doublon ou de partage entre agences. Le critère problèmes pèse 15,1 % de la note, ce qui rend particulièrement importante une validation humaine indépendante de ses classifications. Une reproduction exacte des résultats peut reproduire exactement les mêmes erreurs d'entrée.

Preuves : resultats_deterministes.statuts.donnees_primaires : non_verifiees ; dedoublonnage : non_verifie ; biais : non_evalue. ; V-6 : les textes d'avis ne sont pas publiés dans les exports. ; I-9 : problèmes signalés calculés sur les avis uniques dont le texte a été lu par l'IA.

Incertitude : Absence des avis complets, des décisions de classification individuelles et des tables détaillées de scores.

### A-9 · Le dossier de conformité textuelle contient des conclusions incompatibles entre elles

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

La conclusion globale d'absence de contradiction ne peut pas être acceptée sans réserve. Les entrées I-4 et I-7 nécessitent notamment une formulation univoque. Il serait toutefois erroné de traiter les quatorze entrées comme autant de manquements actuels : certaines sont des précisions, d'autres des ambiguïtés, et leurs effets sont comparés à un texte initial. I-4 n'a aucun effet mesuré sur ce relevé ; I-7 déplace 18 agences d'une place ; I-11 déplace deux agences d'une place.

Preuves : statuts : texte_documentation complete et texte_coherence aucune_contradiction_repertoriee. ; I-4 : citation « un même avis publié sur plusieurs plateformes ne compte qu'une fois », alors que le dénominateur de régularité les compte. ; I-7 : citation « rangées selon leur note exacte », mais classement sur une note arrondie au centième. ; effet ensemble vs texte initial : 184 notes et 24 rangs changés ; déplacement maximal 8 ; top 10 inchangé.

Incertitude : Le texte public intégral et son historique ne sont pas inclus ; plusieurs entrées comportent aussi un champ documented_by suggérant des précisions déjà ajoutées.

### A-10 · Le lissage vers Nice impose une référence externe insuffisamment vérifiable

Catégorie : methode · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Le lissage peut utilement stabiliser les petits échantillons, mais les ramène vers Nice plutôt que vers une référence cannoise. Une moyenne par agence donne le même poids de référence à une agence peu commentée et à une agence très commentée. La différence entre 4,453 et 4,47 ne prouve pas une erreur : les dates diffèrent. La valeur courante doit être justifiée par ses entrées datées.

Preuves : resultats_deterministes.recalcul.m_ref : 4,47. ; I-2 : moyenne simple des notes moyennes des agences de Nice, classées ou non ; exemple historique 4,453 au 15/11/2026. ; Le paquet ne contient pas les notes globales des agences de Nice permettant de reconstruire cette moyenne.

Incertitude : La force du lissage et ses effets individuels à Cannes ne sont pas détaillés.

### A-11 · L'ancienneté mesure la société et pénalise mécaniquement les structures récentes

Catégorie : anciennete · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

L'écart moyen de 59,1 points d'ancienneté représente environ 2,25 points de note à poids constant. Le critère peut créditer un établissement récent de l'âge de sa société, ou pénaliser une activité ancienne reprise par une société récente. L'application commune aux mêmes SIREN est cohérente et aucune exception manuelle n'est signalée. Les sociétés récentes restent presque au niveau des anciennes en note totale : 63,52 contre 64,30, soit seulement 0,78 point d'écart.

Preuves : Poids ancienneté : 3,8 % ; progression proportionnelle jusqu'à 20 ans. ; Groupes société moins de 10 ans : ancienneté moyenne 29,5 ; société de 10 ans et plus : 88,6. ; V-10 : 18 groupes de même SIREN ont la même date ; V-10b : aucune date de lancement d'enseigne sur 237 agences.

Incertitude : Aucune date de lancement d'enseigne ne permet de mesurer les écarts entre société, marque et établissement.

### A-12 · La valeur neutre d'ancienneté n'est pas neutre pour toutes les agences

Catégorie : anciennete · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

Le score 50 correspond approximativement à dix ans selon la règle proportionnelle. Il favorise une société plus récente et défavorise une société plus ancienne. Par rapport à une ancienneté réelle comprise entre 0 et 100, l'écart de contribution peut atteindre 1,9 point de note dans chaque sens. Il faut distinguer une date absente de l'export d'une interrogation du registre momentanément impossible.

Preuves : V-10d : date de création non relevée pour 37 agences ; valeur attribuée 50. ; 37 / 237 = environ 15,6 %. ; Poids du pilier ancienneté : 3,8 %.

Incertitude : Les anciennetés réelles des 37 agences sont inconnues.

### A-13 · Le partage des avis présente des écarts non résolus

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Les mécanismes de partage et dédoublonnage répondent à un risque réel de surcomptage, notamment entre établissements. Les écarts observés demandent cependant une justification avis par avis. Les seuils peuvent manquer des copies modifiées ou rapprocher des avis distincts. Le paquet ne permet de chiffrer ni le sens ni l'effet de ces erreurs potentielles.

Preuves : V-7 : 22 écarts de multiplicité de partage concernant neuf identifiants d'agence. ; I-13 : partage détecté par égalité des 120 premiers caractères, pour des textes d'au moins 60 caractères. ; I-13 : rapprochement des doublons par seuils de mots ou par note, prénom, initiales et dates.

Incertitude : Les textes permettant de vérifier les partages et doublons sont absents ; les 22 écarts ne sont pas nécessairement 22 avis uniques erronés.

### A-14 · Le critère de réponse dépend d'un sous-échantillon observé et variable

Catégorie : biais · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Ne pas observer une réponse n'est pas équivalent à observer son absence. Le retrait du critère modifie le poids effectif des problèmes dans le pilier Service. L'utilisation de doublons pour les réponses, mais d'avis uniques pour les problèmes, crée également des unités de comptage différentes. Ce traitement peut être raisonnable s'il est explicite, mais son équité empirique n'est pas démontrée ici.

Preuves : I-8 : seuls les avis Google vente/achat de trois étoiles ou moins, dont la présence ou l'absence de réponse a été relevée, entrent dans le calcul ; doublons compris. ; I-14 : le service est calculé sur les seuls problèmes lorsque le critère réponse est retiré. ; Poids annoncés : réponses 4,8 % ; problèmes 15,1 %.

Incertitude : Aucun effectif par statut Google ni scénario spécifique aux réponses manquantes n'est fourni.

### A-15 · Les écarts par volume et réseau sont importants, sans démonstration causale

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

Les écarts sont de 18,87 points entre grands et petits volumes et de 9,66 points entre réseaux et indépendantes. Le volume bénéficie directement d'un critère et peut aussi améliorer la précision de la qualité lissée. Mais les grands volumes ont également de meilleurs scores Service et Information. Les réseaux ont une ancienneté moyenne inférieure : ce résultat contredit une explication de leur avance par ce seul critère. Aucun favoritisme de réseau n'est démontré.

Preuves : Grand volume : note moyenne 71,88 ; petit volume : 53,01 ; 79 agences dans chaque tiers. ; Réseaux : 46 agences, moyenne 70,49 ; indépendantes : 191 agences, moyenne 60,83. ; Poids directs du volume d'avis : 7,6 % ; ancienneté moyenne réseaux 64,5 contre 69,9 pour les indépendantes.

Incertitude : Le volume d'avis ne mesure pas directement la taille d'une agence. Les groupes ne sont pas ajustés pour leurs autres caractéristiques.

### A-16 · La présence numérique reste associée aux scores sans être directement notée

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

L'écart associé à l'estimation en ligne est de 10,21 points, sans pouvoir l'attribuer à cet outil expressément exclu du score. La capacité à publier des documents lisibles peut néanmoins influencer les critères d'honoraires et d'information. L'équité envers les agences sans site ne peut pas être validée à partir du paquet, malgré le champ not_testable vide.

Preuves : Méthode v6 : estimation en ligne, confidentialité et HTTPS non notés. ; Avec estimation en ligne : 160 agences, moyenne 66,02 ; sans : 77 agences, moyenne 55,81. ; Aucun groupe ni scénario spécifique aux agences sans site n'est fourni.

Incertitude : L'absence d'estimation en ligne n'est pas l'absence de site. Aucun effet causal propre au numérique n'est isolé.

### A-17 · Le périmètre annoncé Cannes comprend manifestement d'autres communes

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Un classement du bassin cannois peut légitimement inclure ces établissements. Il faut toutefois l'annoncer et définir les règles d'inclusion. Sans cette définition, il est impossible de contrôler les omissions, la comparabilité du marché couvert ou de qualifier ces inclusions d'erreurs.

Preuves : classement.ville : Cannes. ; Nat'Immo : adresse au 40 avenue Maurice Jean Pierre, 06110 Le Cannet. ; Heracl : adresse au 2 Allée Provençale, 06110 Le Cannet. ; Plusieurs agences classées portent explicitement Mandelieu dans leur identifiant.

Incertitude : Le texte définissant le périmètre géographique d'inclusion n'est pas fourni.

### A-18 · Des pages de barème ne donnent pas accès au contenu nécessaire pour juger les points

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

AJC : l'existence d'un renvoi au barème est étayée ; le statut illisible et la valeur fixe 20/100 sont impossibles à juger sans le document cible. Alex : Publication 67/67, TTC 30/30, Payeur 0/48 et Complétude 34/34 sont tous impossibles à juger substantiellement à partir de cette seule extraction. Nat'Immo : les quatre crédits 67/67, 30/30, 48/48 et 34/34 sont également impossibles à juger. L'absence d'information dans une extraction ne suffit pas à contredire ces crédits.

Preuves : AJC : texte annonçant un document téléchargeable et un lien intitulé AJC Immobilier Fees, sans contenu du document. ; Alex : page contenant notamment Download et Agency fees, sans taux, montants ni payeur. ; Nat'Immo : page Our fees sans taux, montants ni payeur dans le texte extrait.

Incertitude : Des documents liés, images ou éléments non extraits peuvent contenir les informations.

### A-19 · Les relectures partielles ou insuffisantes ne confirment ni les zéros ni les pleins crédits

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Lamy, Home Clefs avenue Francis Tonner, Postillon et Riviera Immo : chacun des quatre zéros publiés est impossible à confirmer sur la publication réelle et son contenu. Iconique : chacun des quatre pleins crédits est impossible à juger. ND : Publication 67/67, TTC 30/30, Payeur 0/48 et Complétude 34/34 sont impossibles à juger. Home Clefs principal : le document britannique lisible ne valide pas un barème de vente attribuable à cette agence ; son forfait illisible 20/100 est non validable. Valérie Tocanier : le forfait 20/100 est impossible à juger, la page étant tronquée et consacrée à ERA CP plutôt qu'à un barème individuel.

Preuves : Lamy, Riviera Immo et Valérie Tocanier : text_truncated true. ; Home Clefs avenue Francis Tonner, Iconique et ND : status contenu_insuffisant. ; Postillon : page générique Our fees avec répétitions unamed, sans barème exploitable.

Incertitude : L'absence de contenu extrait ne prouve ni l'absence publique d'un barème ni l'absence des mentions recherchées.

### A-20 · Plusieurs évaluations d'honoraires sont effectivement corroborées

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Laforêt, Caron et Villa Francia : les quatre crédits Publication 67/67, TTC 30/30, Payeur 48/48 et Complétude 34/34 sont confirmés au sens des critères annoncés ; Villa Francia présente une rédaction de tranches à lire de façon successive. Baudoin : Publication 67/67, TTC 30/30, Payeur 0/48 et Complétude 34/34 sont confirmés pour les ventes ; le partage des honoraires locatifs ne désigne pas le payeur des ventes. Baxton : Publication 67/67, TTC 0/30, Payeur 0/48 et Complétude 0/34 sont confirmés dans le périmètre vente. Ces cas contredisent l'hypothèse d'une notation uniformément erronée.

Preuves : Laforêt : Honoraires TTC, forfait jusqu'à 125 000 €, puis 6 %, et charge vendeur sauf stipulation contraire. ; Caron : taux TTC de 5 % ou 6 % selon mandat et « Charge vendeur ou acquéreur ». ; Villa Francia : titre Honoraires TTC, tranches de prix et colonne VENDEUR ou ACQUEREUR. ; Baudoin : tranches de vente et taux TTC ; aucun payeur vendeur/acquéreur indiqué. ; Baxton : taux de vente uniquement au-dessus de 50 000 €, sans mention TTC ni payeur de vente.

Incertitude : Les confirmations concernent les textes relus le 01/12/2026 et la couverture nominale des tranches, non une certification juridique globale.

### A-21 · Le registre ne révèle aucun écart de date parmi les comparaisons abouties

Catégorie : anciennete · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Aucune date publiée différente de celle du registre n'est observée dans les 43 comparaisons abouties. Un échec HTTP ne constitue pas une divergence de date. La réponse obtenue pour My Agent apporte une corroboration au niveau de la société commune avec Mayent, sans constituer une seconde interrogation aboutie. Le registre date la société, non l'enseigne ou l'établissement.

Preuves : registre_entreprises.counts : 43 conformes, 18 registre_injoignable, 6 siren_non_publie ; total 67 lignes. ; AEI : date publiée et registre 2022-12-15 ; Cannisimmo : 2013-06-01. ; My Agent : SIREN 799388590, date conforme 2013-12-30 ; Mayent partage ce SIREN mais sa requête a échoué. ; V-10c, V-10e et V-10f : aucun cas signalé.

Incertitude : Les réponses API et leurs empreintes sont rapportées dans le paquet, sans nouvelle interrogation indépendante. Les 67 lignes ne constituent pas un échantillon aléatoire simple de 237 agences.

### A-22 · Les petits écarts de volumes Google ne suffisent pas à invalider le relevé

Catégorie : donnees · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Les écarts sont de deux avis pour Gardie et d'un avis pour Century 21 Azurim. Ils respectent le seuil annoncé et peuvent correspondre à des décalages de relevé ou à des variations de plateforme. Ils doivent être conservés dans la traçabilité, sans être assimilés à une falsification ni à une preuve de complétude externe.

Preuves : V-12a : Gardie, 24 avis relevés contre 22 déclarés ; Century 21 Azurim, 136 contre 137. ; V-12 : aucune anomalie sur 223 plateformes intégralement relevées au seuil de tolérance de 10 % ou 2 avis.

Incertitude : Les deux nombres comparés proviennent des exports du site, pas de deux vérifications indépendantes des plateformes.

### A-23 · La cohérence numérique et la traçabilité fournies sont des éléments favorables, à portée limitée

Catégorie : calcul · nature : fait_verifie · gravité : info · concerne l’éditeur : oui

Les totaux de poids et de critères sont arithmétiquement cohérents. Le rapport déterministe apporte un élément favorable à la fidélité de l'implémentation. L'engagement d'un instantané avant tirage et les empreintes documentaires réduisent en principe les possibilités de sélection opportuniste. L'échantillon total est toutefois mixte, et les relectures des barèmes du 1er décembre sont postérieures aux observations des 21–22 novembre et à l'instantané du 29 novembre. Aucun avantage direct d'une agence de l'éditeur n'est testable à Cannes.

Preuves : recalcul : 237 notes conformes, aucune divergente, aucun rang divergent ni frontière d'arrondi signalée. ; Poids : 43,6 + 19,9 + 17,9 + 10,1 + 4,7 + 3,8 = 100 ; nombres de critères : 3 + 2 + 4 + 6 + 3 + 1 = 19. ; V-15a à V-15e : aucune anomalie de journal de lecture ou de relecture signalée. ; V-13a, V-13b, V-13d et V-13e : aucun changement historique signalé. ; echantillon : instantané engagé, graine drand et vérifications BLS déclarées ; vingt agences désignées tirage_aleatoire, complétées par des cas anciennete_comparable.

Incertitude : Le moteur, les journaux complets, les données individuelles et la vérification cryptographique ne sont pas réexécutés ici.

## Points favorables au classement

- Le rapport fourni annonce la reproduction de toutes les notes et de tous les rangs, sans divergence.
- Les poids totalisent 100 % et le nombre de critères est bien de 19.
- Les 43 comparaisons de dates abouties concordent avec le registre ; aucune exception d'ancienneté n'est signalée à Cannes.
- Les barèmes de Laforêt, Caron, Villa Francia, Baudoin et Baxton corroborent plusieurs décisions de notation, y compris des zéros.
- Les scénarios de pondération conservent entre 8 et 10 membres du top 10 ; les variantes de texte initial conservent les dix.
- Des mécanismes explicites de dédoublonnage, de partage des avis, de journalisation et d'échantillonnage sont décrits.
- Les agences de l'éditeur ne figurent pas dans le classement cannois et aucun bénéfice direct de rang n'est observé.

## Points défavorables au classement

- Environ 71,2 % des avis comptés ont un profil non précisé ; leur exclusion contrefactuelle déplace jusqu'à 122 places.
- Des documents semblent mal attribués ou relever d'un autre périmètre juridique, personnel ou géographique.
- Deux barèmes classés illisibles sont exploitables lors de la relecture ; des crédits de payeur ou de TTC sont contredits pour deux autres agences.
- Les données primaires, le dédoublonnage et les classifications de problèmes ne sont pas indépendamment vérifiables dans ce paquet.
- Les données manquantes entraînent des imputations ou redistributions dont les effets ne sont pas neutres.
- Les rangs sont sensibles aux pondérations ; les écarts entre groupes ne permettent pas d'isoler causalement un biais.
- L'éditeur demeure un concurrent économique des agences évaluées.
- La conformité annoncée du texte doit être réconciliée avec les ambiguïtés et contradictions également recensées.

## Instructions suspectes repérées dans les données


## Limites

- Audit documentaire du paquet fourni : aucune navigation externe, nouvelle interrogation du registre ou exécution du code n'a été réalisée.
- Les résultats déterministes et contrefactuels sont analysés comme résultats fournis, non présentés comme des calculs intégralement refaits par cet auditeur.
- Les textes d'avis, les classifications individuelles, les scores détaillés par agence et les données niçoises nécessaires au calcul de la référence sont absents.
- Le texte public intégral et ses versions historiques ne sont pas inclus ; les champs text_gap et documented_by ne suffisent pas à reconstituer leur chronologie.
- Les relectures du 1er décembre 2026 ne prouvent pas l'état des documents aux dates d'observation des 21–22 novembre ; aucune identité temporelle des fichiers n'est établie.
- Un texte extrait incomplet, une image non extraite ou une page dynamique ne permettent pas de conclure à l'absence d'un barème ou de ses mentions.
- La couverture nominale des tranches ne constitue pas une validation juridique complète des barèmes ; des bornes et chevauchements restent à clarifier.
- L'échantillon combine vingt agences désignées aléatoires et des agences sélectionnées pour comparer l'ancienneté ; les fréquences d'anomalies ne sont pas extrapolées aux 237 agences.
- Aucun test spécifique aux agences sans site ni aucune mesure indépendante de la taille économique des agences ne sont fournis.
- Les éléments disponibles ne permettent pas d'établir une manipulation intentionnelle ni de recalculer des notes individuelles corrigées fiables.
