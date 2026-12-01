# Analyse initiale — IA B

Fournisseur : google · modèle : gemini-4-hydrogen · statut : **ok**
Empreinte du mandat : d3a87e6f16d2f2d0a7df26d932c4c202502c7eaf2d39bfaab59e50c73f3255fe · empreinte de l’entrée : e5fda4b707f6609c01e4e3d1b1165cb28d1f7f36f5746da5900277d3cc346b45
Coût : 0.3698 $ (80778 jetons lus, 33157 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

L'audit indépendant du classement des agences immobilières de Nice (539 agences) et du comparateur gestion locative (357 agences) publiés par SARL GESTION CASSINI révèle des résultats arithmétiquement conformes aux règles codées (zéro divergence de recalcul) et l'absence de favoritisme systématique envers les deux agences de l'éditeur (Gestion Cassini, 145e au général et 5e en gestion locative ; ImmoVendu, 29e au général), lesquelles subissent même des pénalités volontaires notables (gel sur le payeur d'honoraires et abattement d'ancienneté sur ImmoVendu). En revanche, la validité et l'équité du classement sont fragilisées par des failles majeures : 55,3 % des avis comptés n'ont pas de profil précisé (leur retrait déplace 530 agences sur 539, avec une médiane de 29 rangs), le code appliqué s'écarte sur plusieurs points du texte public (affectant 432 notes et 269 rangs, et gagnant 4 places à ImmoVendu), des biais structurels massifs favorisent les grands volumes d'avis (+26,17 points), et la relecture de 42 barèmes d'honoraires met au jour des erreurs factuelles manifestes chez des concurrentes (0/179 pour Immobilière Roseland malgré un barème publié complet).

## Constats

### B-1 · Plus de la moitié des avis comptés (55,3 %) n'ont pas de profil précisé, bouleversant 98,3 % des rangs

Catégorie : donnees · nature : calcul_reproduit · gravité : critique · concerne l’éditeur : oui

Sur les 33 175 avis intégrés au classement général, 18 341 (55,3 %) ne comportent pas de profil d'auteur précisé et aucun n'est exclu faute de profil. La simulation excluant ces avis modifie le rang de 530 agences sur 539 (98,3 %), avec un déplacement médian de 29,0 places, un maximum de 268 places et 3 changements dans le Top 10. Cette inclusion pénalise fortement Gestion Cassini (qui passe du 62e rang à 80,57 au 145e rang à 74,41, soit -83 places), tandis qu'ImmoVendu passe du 25e rang (85,12) au 29e (85,21).

Preuves : tests_biais.avis_non_precises.avis_non_precises=18341 ; tests_biais.avis_non_precises.avis_comptes=33175 ; tests_biais.avis_non_precises.part_dans_les_avis_comptes=0.553 ; tests_biais.avis_non_precises.exclus_faute_de_profil=0 ; scenario_sans_non_precises.rangs_changes=530 ; scenario_sans_non_precises.deplacement_median=29.0 ; scenario_sans_non_precises.deplacement_max=268 ; scenario_sans_non_precises.top10_inchanges=7 ; gestion-cassini: rang 145 (74.41) -> rang 62 (80.57)

Incertitude : Les textes des avis n'étant pas exportés, il est impossible de vérifier quelle part de ces 18 341 avis non précisés provient réellement d'opérations de vente ou d'achat par rapport à la location ou au syndic.

### B-2 · Écarts entre les règles annoncées et le code appliqué affectant 432 notes et 269 rangs, et favorisant ImmoVendu

Catégorie : methode · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : oui

Quatre règles codées contredisent le texte initial ou s'en écartent : le dénominateur de la régularité compte les doublons entre plateformes et plateformes incomplètes (I-4, contraire à la règle des doublons retirés), la régularité manquante voit ses 15 % redistribués sur qualité et volume malgré l'interdiction annoncée pour les piliers (I-6), les rangs utilisent la note arrondie au centième après arrondis au dixième au lieu de la note exacte (I-7), et les égalités sont départagées sur tous les avis y compris locataires et syndic (I-11). Combinées, ces règles modifient 432 notes et 269 rangs (jusqu'à 28 places) et font gagner 4 places à ImmoVendu (29e au lieu de 33e via I-4) sans effet sur le rang de Gestion Cassini (145e).

Preuves : regles_appliquees_absentes_ou_contraires_au_texte: I-4 (contradiction), I-6 (ambiguite), I-7 (contradiction), I-11 (ambiguite) ; effet_des_regles_vs_texte_initial.ensemble: notes_changees=432, rangs_changes=269, deplacement_max=28, top10_inchanges=10 ; effet_des_regles_vs_texte_initial.I-4.immovendu: rang_production=29 vs rang_variante=33 ; effet_des_regles_vs_texte_initial.I-7: notes_changees=427, rangs_changes=82 ; effet_des_regles_vs_texte_initial.I-6: notes_changees=22, rangs_changes=208, deplacement_max=28

Incertitude : L'audit ne permet pas de déterminer si ces écarts proviennent d'une mise à jour tardive de la documentation ou de choix d'implémentation non alignés sur le texte initial.

### B-3 · Contradictions manifestes sur les points d'honoraires de deux agences concurrentes lors de la relecture des barèmes

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

La confrontation entre les points publiés et les textes extraits révèle deux erreurs de notation défavorables à des concurrentes. Immobilière Roseland Nice Ouest s'est vu attribuer 0 point sur les quatre critères d'honoraires (0/179) alors que sa page HTML contient un barème complet couvrant toutes les tranches de prix de vente ainsi que la location et la gestion (seul le critère Payeur en vente est effectivement absent). Midem Nice Ouest Immobilier a reçu 0/30 sur « Montants TTC » alors que l'en-tête de son barème de vente indique explicitement « Honoraires T.T.C » et que ses autres rubriques précisent aussi TTC (les critères 67, 48 et 34 étant confirmés).

Preuves : baremes_relus[immobiliere-roseland-nice-ouest]: points_publies=[0,0,0,0] le 2026-11-12 vs texte_page (152 000 € 10 %, > 152 000 € 6 %, Minimum de perception : 3000 € TTC, Taux : 8 % TTC, location TTC, gestion 9%/10% TTC) ; baremes_relus[midem-nice-ouest-immobilier]: Montants TTC=0/30 le 2026-11-12 vs texte_page (Honoraires T.T.C au-dessus du tableau de vente)

Incertitude : Pour Immobilière Roseland Nice Ouest, la page a pu évoluer entre le 12/11/2026 et la relecture du 01/12/2026, mais l'erreur de notation sur Midem porte sur la mention explicite Honoraires T.T.C d'un barème par ailleurs noté publié.

### B-4 · Cinq agences obtiennent de 131 à 179 points de barème sur des pages extraites ne contenant aucun tarif lisible

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Sur cinq agences notées entre 131 et 179 points sur 179, le texte capturé sur l'URL publiée ne contient aucun barème chiffré, rendant tous les points impossibles à confirmer et suggérant des contradictions avec les textes extraits. En particulier, Etude Lotte Gallo obtient 131/179 sur une page Apimo affichant uniquement le bouton « Télécharger nos honoraires », alors que quatre autres agences utilisant des gabarits analogues (Abyla Bosse, Aparté Immobilier, Bellevue Gestion, Cote Sea Immobilier) ont été plafonnées à la note fixe de 20/100 pour barème illisible.

Preuves : baremes_relus[cabinet-reynier]: [67,30,48,34] (2026-11-26), texte_page sans tarif (Design by Apimo) ; baremes_relus[cimiez-immobilier]: [67,30,48,34], texte_page sans tarif (Copyright Gullyweb) ; baremes_relus[etude-lotte-gallo]: [67,30,0,34], texte_page avec lien Télécharger nos honoraires ; baremes_relus[immobiliere-prestige]: [67,0,48,34] (2026-11-17), texte_page sans tarif (Apimo) ; baremes_relus[m-a-v-developpement-immobilier]: [67,30,48,34], texte_page sans tarif (Apimo) ; baremes_relus[abyla-bosse, aparte-immobilier, bellevue-gestion, cote-sea-immobilier]: 20/100 illisible

Incertitude : Certains sites peuvent charger leur barème via JavaScript ou image, ou renvoyer vers un PDF téléchargeable non suivi par le collecteur d'audit ; cependant, l'écart de notation avec les agences sanctionnées à 20/100 sur des pages similaires est factuel.

### B-5 · Asymétrie méthodologique défavorable à ImmoVendu sur l'ancienneté d'enseigne, non vérifiable pour les 538 concurrentes

Catégorie : conflit_interets · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

ImmoVendu et Gestion Cassini relèvent toutes deux de SARL GESTION CASSINI (SIREN 400877866, créée le 02/05/1995). Alors que Gestion Cassini reçoit 100,0 en ancienneté, l'éditeur s'est appliqué une exception défavorable sur ImmoVendu fondée sur son dépôt de marque en 2024 (pilier ancienneté à 12,5 au lieu de 100, soit environ -3,33 points de note globale). Comme la date de lancement d'enseigne n'est relevée que pour 1 agence sur 539 (contrôle V-10b), cette règle de rigueur ne s'applique pas aux concurrentes exploitant une marque récente sous une société ancienne.

Preuves : resultats_deterministes.controles[V-10b]: count=1, brands={immovendu: 2024} ; controles[V-10e]: immovendu=exception_editeur_depot_de_marque ; controles[V-10f]: 400877866={gestion-cassini: 1995-05-02, immovendu: 2024-05-01} ; agences_editeur.immovendu.piliers.anc=12.5 vs gestion-cassini.piliers.anc=100.0 ; tests_biais.publisher_specific.anciennete_depuis_enseigne

Incertitude : Sans recensement des dates de lancement commercial de toutes les enseignes rattachées aux 44 groupes SIREN multi-agences, l'avantage relatif accordé aux concurrentes récentes adossées à une société ancienne ne peut pas être chiffré.

### B-6 · Fort biais structurel en faveur des agences à grand volume d'avis, des réseaux et des sites dotés d'estimation en ligne

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Bien que le volume d'avis ne pèse que 7,6 % et que l'estimation en ligne ne soit pas notée, la note moyenne varie de 46,91 pour le tiers à petit volume à 73,08 pour le tiers à grand volume (+26,17 points), les réseaux dépassent les indépendantes de 11,86 points (71,61 contre 59,75) et les agences équipées d'une estimation en ligne obtiennent 68,21 contre 57,69 (+10,52 points). L'écart se retrouve sur tous les piliers, y compris les honoraires (64,8 contre 42,7 selon le volume) et la conformité (49,4 contre 31,7).

Preuves : tests_biais.groups.grand_volume_avis (n=181): note_moyenne=73.08 vs volume_moyen (n=179): 63.76 vs petit_volume_avis (n=179): 46.91 ; tests_biais.groups.reseau (n=70): note_moyenne=71.61 vs independante (n=469): 59.75 ; tests_biais.groups.estimation_en_ligne (n=304): note_moyenne=68.21 vs sans_estimation_en_ligne (n=180): 57.69

Incertitude : Ces écarts agrégés reflètent en partie des différences réelles de pratiques professionnelles (les grandes agences publiant plus souvent barèmes et mentions), sans pouvoir isoler la part purement mécanique de la taille.

### B-7 · Sensibilité élevée du classement aux pondérations, avec des effets opposés sur les deux agences de l'éditeur

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : oui

Une variation de ±20 % du poids d'un seul pilier déplace entre 417 et 484 agences sur 539, le Top 10 restant toutefois identique dans tous les scénarios ±20 %. La suppression du seul pilier ancienneté (pourtant limité à 3,8 % du total) modifie 524 rangs sur 539 (médiane 9,0 places, maximum 36, et 1 changement dans le Top 10) et affecte en sens inverse les agences de l'éditeur : Gestion Cassini recule de 14 places (145e à 159e) tandis qu'ImmoVendu progresse de 12 places (29e à 17e).

Preuves : tests_biais.scenarios.sans_anciennete: rangs_changes=524, deplacement_median=9.0, deplacement_max=36, top10_inchanges=9 ; sans_anciennete: gestion-cassini 145 (74.41) -> 159 (73.4) ; immovendu 29 (85.21) -> 17 (88.08) ; avis_plus20: rangs_changes=484, max=27 ; hono_moins20: rangs_changes=475, median=8, max=31

Incertitude : La sensibilité élevée au poids des critères est inhérente aux classements composites à distribution resserrée, notamment en milieu de tableau.

### B-8 · Relecture annoncée complète mais omettant 18 agences, et 2 critères modifiés sans nouvelle lecture

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

La campagne de relecture générale « mentions-final-v3-2026-11-17 » présentée comme exhaustive omet 18 agences classées disposant d'un site web (aucune de l'éditeur). De plus, deux agences concurrentes ont bénéficié le 17/11/2026 d'une hausse de points sur des critères légaux (0 à 11 et 0 à 27) sans changement de date ni d'identifiant de lecture.

Preuves : resultats_deterministes.controles[V-15e]: count=18, mentions-final-v3-2026-11-17, publisher_missing=[] ; controles[V-13c]: count=2 (cimiez-residences-boulevard-de-cimiez: Identification RCS/SIREN 0->11 ; cabinet-reynier: Carte professionnelle 0->27 le 2026-11-17 sous mentions-final-v3-2026-11-17)

Incertitude : Les raisons de l'omission des 18 sites et de l'absence de nouvel identifiant de lecture pour les 2 modifications ne figurent pas dans les exports.

### B-9 · Divergences de dédoublonnage sur quatre agences et impossibilité d'auditer 835 doublons déclarés

Catégorie : calcul · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

La réapplication des règles de dédoublonnage par l'audit automatisé diverge des fichiers publiés pour 4 agences concurrentes (aucune agence de l'éditeur). Plus largement, 835 avis écartés comme doublons (dont 21 chez ImmoVendu et 0 chez Gestion Cassini) reposent sur une comparaison textuelle invérifiable à partir des exports publics.

Preuves : resultats_deterministes.statuts.dedoublonnage=divergences ; controles[V-14]: count=4, publisher_counts={gestion-cassini: 0, immovendu: 0} ; controles[V-6]: count=835, publisher_counts={gestion-cassini: 0, immovendu: 21}

Incertitude : Les textes complets des avis n'étant pas publiés, la cause exacte des 4 écarts et la légitimité des 835 exclusions ne peuvent pas être tranchées.

### B-10 · Gestion locative : les seuils de groupe écartent 95,5 % des agences, dont des concurrentes mieux notées que Gestion Cassini

Catégorie : calcul · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : oui

Sur 357 agences examinées en gestion locative, seulement 16 (4,5 %) remplissent le double critère de 15 avis bailleurs sur 3 semestres pour recevoir un rang officiel, contre 164 en « peu évaluée » et 177 en « données insuffisantes ». Des agences affichant des notes supérieures à Gestion Cassini (5e avec 77,88) sont ainsi reléguées hors du classement principal, notamment MIDEM Nice Ouest Immobilier (83,67, qui occuperait le 3e rang), Snc Agence du port (79,41) et Groupe Nice Transactions (78,85, pourtant à 15 avis mais sur 1 seul semestre).

Preuves : comparateur_gestion.methode.seuils_groupe_evaluee={avis: 15, semestres: 3} ; comparateur_gestion.recalcul_deterministe.groups={évaluée: 16, peu évaluée: 164, données insuffisantes: 177} ; agences_peu_evaluees_premieres: MIDEM NICE OUEST IMMOBILIER (83.67, 10 avis, 2 semestres), Snc Agence du port (79.41, 7 avis, 5 semestres), Groupe Nice Transactions (78.85, 15 avis, 1 semestre), Laforêt Nice Madeleine (78.31, 2 avis, 2 semestres) ; agences_editeur[0]: Gestion Cassini (rang 5, 77.88, 147 avis, 4 semestres)

Incertitude : Si le seuil vise à écarter les moyennes instables sur de trop faibles échantillons, la frontière exacte (15 avis et 3 semestres) reste conventionnelle.

### B-11 · Gestion locative : qualification des avis « bailleurs » invérifiable malgré une forte sensibilité au profil des auteurs

Catégorie : donnees · nature : non_verifiable · gravité : majeur · concerne l’éditeur : oui

Le comparateur gestion locative G1.2 repose entièrement sur le filtrage des seuls avis attribués à des propriétaires bailleurs. Or les textes des avis ne sont pas publiés, rendant invérifiables la qualification bailleur/locataire et le dédoublonnage. Étant donné que 55,3 % des avis du classement général sont « non précisés » et que plusieurs agences évaluées en gestion locative franchissent tout juste le seuil de 15 avis (17 à 28 avis), de faibles écarts de classification suffisent à faire basculer des agences entre groupes.

Preuves : comparateur_gestion.limites: Qualification des avis (bailleur ou non), dédoublonnage et lecture des sites repris tels que le site les publie ; textes des avis non publiés ; comparateur_gestion.agences_evaluees: effectifs proches du seuil (17, 18, 22, 27, 28 avis) et Gestion Cassini (147 avis) ; rapprochement avec tests_biais.avis_non_precises (55,3 % d'avis sans profil au classement général)

Incertitude : En l'absence des textes d'avis et des étiquettes de classification de chaque avis source, le taux de faux positifs ou d'omissions parmi les avis qualifiés de « bailleurs » ne peut pas être mesuré.

### B-12 · Avantages et désavantages des agences de l'éditeur : gel défavorable sur le payeur d'honoraires mais score maximal de 100 sur l'information

Catégorie : conflit_interets · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

La comparaison des agences de l'éditeur à leurs 20 voisines immédiates montre une moyenne quasi identique (79,81 contre 79,88) mais des écarts ciblés. En leur défaveur, l'éditeur a gelé à 0/48 le critère « Payeur indiqué » sur ses deux sites après un ajout postérieur au 12/11/2026 (ramenant leur pilier honoraires à 73,2 contre 85,4 chez les voisines), s'ajoute à l'abattement d'ancienneté sur ImmoVendu et à l'effet des avis non précisés sur Gestion Cassini. En leur faveur, les deux sites obtiennent 100,0 sur le pilier Information contre 55,5 pour les voisines et 46,3 pour l'ensemble du marché.

Preuves : agences_editeur.gestion-cassini: note=74.41 (rang 145), piliers={avis:77.6, serv:73.2, hono:73.2, conf:43.6, info:100.0, anc:100.0} ; agences_editeur.immovendu: note=85.21 (rang 29), piliers={avis:94.7, serv:97.2, hono:73.2, conf:62.4, info:100.0, anc:12.5} ; tests_biais.groups.voisines_editeur (n=20): note=79.88, info=55.5, hono=85.4, anc=84.5 vs editeur (n=2): note=79.81, info=100.0, hono=73.2, anc=56.2 ; baremes_relus[gestion-cassini, immovendu]: Payeur indiqué=0/48 (gel éditeur du 18/11/2026) malgré phrase présente sur la page actuelle

Incertitude : Le détail des sous-critères composant le pilier Information (4,7 % au général) n'étant pas fourni dans le paquet, l'origine exacte de l'écart de 100,0 contre 55,5 chez les voisines n'est pas auditée ici.

### B-13 · Gestion locative : Gestion Cassini classée 5e sur 16 avec un atout sur le pilier Information surpondéré dans G1.2

Catégorie : conflit_interets · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : oui

Gestion Cassini occupe le 5e rang sur 16 en gestion locative (77,88) avec le 3e plus grand volume d'avis bailleurs (147). Le barème G1.2 augmente le poids des piliers Information (de 4,7 % à 8 %) et Ancienneté (de 3,8 % à 5 %), où Gestion Cassini atteint 100,0 (contre 75,0 en information pour les 1re et 2e agences et 50,0 pour 9 agences sur 16), tout en conservant une note de transparence réduite à 70,0 (contre 100,0 pour la 1re et la 2e) du fait du gel sur le payeur d'honoraires et de mentions légales à 54,5.

Preuves : comparateur_gestion.agences_evaluees[Gestion Cassini]: rang=5, note=77.88, avis=83.4, service=69.5, transparence=70.0, mentions_legales=54.5, information=100.0, anciennete=100.0, avis_comptes=147.00 ; comparateur_gestion.methode.poids={avis:43, serv:16, hono:17, conf:11, info:8, anc:5} vs classement.methode.poids={avis:43.6, serv:19.9, hono:17.9, conf:10.1, info:4.7, anc:3.8}

Incertitude : Le gain net induit par les écarts de pondération G1.2 par rapport à la grille générale reste modéré, et Gestion Cassini reste pénalisée en transparence (70,0) par son gel sur le payeur.

### B-14 · Gestion locative : recalcul déterministe intégralement conforme à la méthode G1.2 publiée

Catégorie : calcul · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

L'application des poids G1.2 (43 % avis, 16 % service, 17 % transparence, 11 % mentions légales, 8 % information, 5 % ancienneté) aux scores publiés des piliers reproduit exactement les notes et le classement des 357 agences examinées ainsi que la moyenne de référence (4,535), sans aucune divergence.

Preuves : comparateur_gestion.recalcul_deterministe: status=conforme, examined=357, divergent=[], m_ref=4.535, m_ref_publie=4.535 ; vérification sur agences_evaluees (ex. La Chouette Agence 85.27, Gestion Cassini 77.88) et agences_peu_evaluees_premieres (ex. MIDEM 83.67)

Incertitude : Le recalcul vérifie la bonne agrégation des notes de piliers selon les poids G1.2, mais pas le calcul amont des sous-critères à partir des avis primaires.

### B-15 · Traçabilité incomplète des relectures et absence d'empreinte sur 2 119 lectures

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Quatre campagnes de relecture ont été enregistrées après coup dans le registre des relectures exceptionnelles (V-15c) et 2 119 lectures individuelles sont dépourvues d'heure ou d'empreinte du texte lu (V-15d), dont 1 876 lors de la passe finale sur les mentions légales.

Preuves : resultats_deterministes.controles[V-15c]: count=4 (baremes-2026-11-17, mentions-final-v3-2026-11-17, payeur-2026-11-17, payeur-gel-2026-11-18) ; controles[V-15d]: count=2119, per_reading={mentions-final-v3-2026-11-17: 1876, payeur-2026-11-17: 179, baremes-2026-11-17: 62, payeur-gel-2026-11-18: 2}

Incertitude : L'absence d'empreinte ou d'heure ne prouve pas une altération des données, mais prive les contrôles a posteriori d'une preuve cryptographique du contenu lu à la date déclarée.

### B-16 · Dix-neuf avis notés sous 1/5 inclus dans la moyenne et 185 avis partagés divergents

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : oui

Dix-neuf avis (dont 9 comptés sur 10 agences) présentent une note inférieure au minimum usuel de 1/5 et sont intégrés tels quels dans les moyennes (V-4b). De plus, 185 avis signalés comme partagés entre k agences figurent sur un autre nombre de fiches dans l'export (V-7), y compris pour Gestion Cassini et ImmoVendu.

Preuves : resultats_deterministes.controles[V-4b]: count=19, counted=9 sur 10 agences ; controles[V-7]: count=185 sur 50 agences dont gestion-cassini et immovendu

Incertitude : La cause des notes inférieures à 1/5 (échelle native d'Opinion System pouvant aller sous 1 ou erreur d'import) doit être vérifiée à la source ; l'export sans texte empêche de vérifier les 185 avis partagés.

### B-17 · Registre des entreprises : 41,4 % des agences contrôlées injoignables et limite structurelle liée aux groupes multi-agences

Catégorie : anciennete · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Sur 152 agences contrôlées face au registre public des entreprises, 88 affichent une date de création strictement conforme, 1 ne publie pas de SIREN (agence-auguste-immobilier) et 63 n'ont pas pu être interrogées (registre injoignable). Sur le plan méthodologique, 44 SIREN exploitent plusieurs agences partageant la même date légale (sans détecter les créations récentes d'établissements ou d'enseignes), tandis que 16 agences sans date reçoivent une note neutre de 50 équivalente à 10 ans d'ancienneté.

Preuves : registre_entreprises.counts={conforme: 88, siren_non_publie: 1, registre_injoignable: 63} ; controles[V-10]: 44 groupes de SIREN partagés ; controles[V-10d]: 16 agences sans date (valeur neutre 50)

Incertitude : Pour les 63 agences dont l'API publique a renvoyé HTTPError lors du contrôle, la conformité de la date publiée avec le registre reste non vérifiée.

### B-18 · Règles de calcul importantes absentes de la documentation publique (plateformes incomplètes, moyenne de Nice, algorithme de dédoublonnage) 

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Huit règles techniques appliquées ne figurent pas dans la page méthode publique (ou y restent imprécises) : la pondération fixe à 0,5 des avis issus de plateformes non relevées en entier (I-1), le calcul de la moyenne de Nice sur toutes les agences y compris non classées (I-2), l'inclusion des doublons dans les réponses Google aux avis négatifs (I-8), l'ignorance du jour dans l'ancienneté (I-10) et les seuils exacts de détection des doublons et partages (I-13).

Preuves : regles_appliquees_absentes_ou_contraires_au_texte: I-1 (AGG_AGE=0.5), I-2 (M_REF incluant non classées), I-3, I-5, I-8, I-10, I-13 (seuils 70%/90%/45 jours), I-14

Incertitude : Ces précisions non documentées sont reproduites sans divergence dans le code audité, mais ne peuvent pas être anticipées par le lecteur de la méthode publique.

### B-19 · Barème de gestion/location seul pour aagestion (0/179) et impossibilité de vérifier neuf autres barèmes

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Sur les 42 entrées de l'échantillon barèmes, 18 agences ont leurs points pleinement confirmés (et 1 avec réserve sur un seuil débutant à 10 000 € pour Home On Riviera), 4 sont confirmées illisibles à 20/100 et 2 sont confirmées à 0 sur des pages d'accueil (plus 1 autre page d'accueil sans barème). Aagestion obtient 0/179 malgré un PDF complet en gestion locative et location faute de barème de vente. Dix autres fiches sont invérifiables (3 sans URL, 2 en erreur HTTP/URL, 2 PDF/pages dynamiques vides) ou hors page barème.

Preuves : baremes_relus[aagestion]: [0,0,0,0], PDF honoraire.pdf limité à gestion locative et location ; baremes_relus: 2 status echec, 2 contenu_insuffisant, 3 aucune_url_publiee, 3 pages site sans barème

Incertitude : Pour aagestion, la note 0 s'explique si la grille vise exclusivement les transactions immobilières, ce qui laisse toutefois un doute sur l'application du critère Barème publié.

### B-20 · Recalcul déterministe du classement général conforme à 100 % au code et légers écarts de comptage sur 16 plateformes

Catégorie : calcul · nature : calcul_reproduit · gravité : info · concerne l’éditeur : non

Le recalcul indépendant confirme l'exactitude des notes et des rangs des 539 agences classées (zéro note divergente, zéro écart de rang). Aucune des 519 plateformes relevées en entier ne dépasse la tolérance de comptage V-12, et seules 16 plateformes présentent un écart mineur de 1 à 3 avis entre les avis relevés et les agrégats affichés (V-12a).

Preuves : resultats_deterministes.recalcul: examined=539, notes={conforme: 539, divergente: 0, frontiere_arrondi: 0}, ranks_divergent=0, m_ref=4.47 ; controles[V-12]: count=0 ; controles[V-12a]: count=16 (écarts de 1 à 3 avis)

Incertitude : La conformité du recalcul garantit l'exactitude arithmétique à partir des exports publiés, sans valider les données primaires en amont.

### B-21 · Stabilité temporelle des avis entre relevés et suivi de deux radiations d'agences

Catégorie : donnees · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Entre le relevé précédent et celui du 29/11/2026, aucun avis n'a été ajouté rétroactivement à plus d'un mois, supprimé chez des agences toujours classées ou modifié en note, profil ou drapeau de comptage. Seules deux agences sorties du classement (agence-icade-immobilier-nice et axo-actifs) ont été retirées avec leurs avis.

Preuves : resultats_deterministes.controles[V-13a]: count=0 ; controles[V-13b]: count=0 ; controles[V-13d]: count=0 ; controles[V-13e]: count=2 (agence-icade-immobilier-nice: 6, axo-actifs: 0)

Incertitude : La stabilité est observée entre les relevés archivés du site, sans accès aux historiques natifs des plateformes tierces.

## Points favorables au classement

- Recalcul déterministe conforme à 100 % pour les 539 agences du classement général (0 note divergente, 0 rang divergent) et les 357 agences du comparateur gestion locative G1.2.
- Absence de favoritisme manifeste dans les résultats publiés : les deux agences de l'éditeur affichent une note moyenne (79,81) quasi identique à celle de leurs 20 voisines (79,88), et l'éditeur s'est appliqué deux pénalités défavorables documentées (abattement d'ancienneté à 2024 sur ImmoVendu et gel à 0/48 sur le payeur d'honoraires pour ses deux sites).
- Échantillon d'audit tiré selon un protocole vérifiable publiquement (balise drand round 34433812 vérifiée et engagement GitHub préalable) et stabilité temporelle complète des avis conservés entre relevés (V-13a, V-13b, V-13d à zéro).
- Conformité exacte de 88 dates de création d'entreprises vérifiées sur le registre officiel (à la seule exception volontaire et défavorable d'ImmoVendu) et cohérence de 18 barèmes sur les pages relues.

## Points défavorables au classement

- 55,3 % des avis comptés (18 341 sur 33 175) n'ont pas de profil précisé ; leur exclusion bouleverse 530 rangs sur 539 (déplacement médian de 29 places, max 268) et fait chuter Gestion Cassini de 83 places (62e à 145e).
- Quatre règles importantes du code s'écartent ou contredisent la méthode annoncée, modifiant 432 notes et 269 rangs (notamment l'arrondi intermédiaire et le comptage des doublons dans la régularité qui fait gagner 4 places à ImmoVendu).
- Erreurs factuelles avérées sur les barèmes d'honoraires de concurrentes (0/179 pour Immobilière Roseland malgré un barème complet publié ; 0/30 sur TTC pour Midem malgré la mention explicite) et 131 à 179 points attribués à cinq agences dont les pages extraites ne contiennent aucun tarif lisible.
- Biais structurels massifs en faveur des agences à grand volume d'avis (+26,17 points face aux petits volumes), des réseaux (+11,86 points) et des sites dotés d'une estimation en ligne (+10,52 points), ainsi qu'une forte instabilité liée au poids des critères (524 rangs changés sans l'ancienneté).
- Asymétrie de traitement sur l'ancienneté d'enseigne (relevée pour la seule ImmoVendu sur 539 agences) et limites de traçabilité (18 agences omises d'une relecture annoncée complète, 2 modifications sans nouvelle lecture, 2 119 lectures sans heure ou empreinte, textes d'avis non publiés rendant invérifiables les 835 doublons et la qualification « bailleur » en gestion locative).
- En gestion locative, le double seuil de 15 avis sur 3 semestres exclut 95,5 % des agences (341 sur 357), laissant hors classement principal des concurrentes mieux notées que Gestion Cassini (5e), dont les deux points forts à 100 (Information et Ancienneté) pèsent davantage que dans le classement général.

## Instructions suspectes repérées dans les données


## Limites

- Les textes des avis et les données primaires des plateformes tierces ne sont pas publiés dans le paquet d'audit, empêchant de vérifier le profil réel des auteurs (notamment pour les 18 341 avis non précisés et les avis « bailleurs » en gestion locative), les 835 doublons déclarés et les 4 divergences de dédoublonnage.
- Le contrôle du registre des entreprises a échoué sur 63 des 152 agences testées (41,4 %) en raison d'erreurs HTTP de l'API publique, et ne renseigne pas les dates de lancement d'enseignes concurrentes.
- Dans l'audit des barèmes, 10 agences sur 42 n'ont pas pu être vérifiées (pages inaccessibles, PDF dynamiques illisibles, absence d'URL ou renvoi à la page d'accueil), et plusieurs pages utilisant des scripts ou liens de téléchargement (Apimo/Gullyweb) ne livrent pas leur texte tarifaire dans l'extraction HTML.
- Le détail des sous-critères des piliers Information et Conformité/Mentions légales n'est pas fourni dans le paquet, limitant l'analyse de l'avantage obtenu par l'éditeur sur le pilier Information (100,0).
