# nice-agencies-open-audit

Auditeur ouvert du classement des agences immobilières publié sur [meilleures-agences-immo-cotedazur.fr](https://meilleures-agences-immo-cotedazur.fr) (anciennement meilleure-agence-nice.fr) : Nice depuis le 15/11/2026 ; Cannes, Antibes, Cagnes-sur-Mer, Menton et Grasse depuis le 22/11/2026.

> **Ce dispositif n'est pas une certification indépendante.** Il est administré par SARL GESTION CASSINI, éditrice du classement et exploitante de deux agences classées (Gestion Cassini et ImmoVendu). Ce qu'il apporte : un code ouvert, des calculs reproductibles par n'importe qui et des rapports publics, y compris défavorables. Voir [GOVERNANCE.md](GOVERNANCE.md) et [CONFLICTS.md](CONFLICTS.md).

## État du projet

| Phase | Contenu | État |
| --- | --- | --- |
| B | Recalcul indépendant, sans IA, archivage des relevés, tests | close le 17/11/2026 après quatre revues de ChatGPT (procès-verbal dans le dépôt) |
| C | Deux IA d'audit (OpenAI, Google Gemini), contrôles à la source | close sous conditions le 17/11/2026 : clôture technique et documentaire, pas une certification ([docs/cloture-phase-c.md](docs/cloture-phase-c.md)) |
| D | Exécution hebdomadaire, signatures, registre, surveillance externe | en cours depuis le 17/11/2026 : archivage hebdomadaire et audit mensuel programmés ; surveillance quotidienne dans le dépôt séparé [nice-agencies-audit-watch](https://github.com/thomasgestioncassini/nice-agencies-audit-watch) (même compte : séparée, pas indépendante de l'éditeur) ; journal des lectures et registre des relectures (V-15) ; registre des audits ([REGISTRE.md](REGISTRE.md)) et attestation Sigstore des nouveaux rapports ; procédure de contestation ([docs/contestation.md](docs/contestation.md)) |
| E | Affichage sur le site | en ligne depuis le 17/11/2026 : ligne sous la date de mise à jour, sans symbole de validation depuis l'audit de ChatGPT du 17/11 (recalcul et examen des IA distingués, constats ouverts comptés ; ❌ et ⚠️ réservés aux écarts, échecs et retards) et page [Audit ouvert](https://meilleure-agence-nice.fr/methode/audit-ouvert/) avec ses limites |

## Autres villes que Nice

Depuis le 22/11/2026, le site publie un dossier de reproduction par ville (`/methode/reproduction/<ville>/`). Chaque lundi, l'auditeur archive ces dossiers dans `snapshots-villes/<ville>/<date>/` et recalcule notes et rangs, ville par ville ; les rapports portent le nom de la ville (`reports/cannes_<date>_<heure>/`).

- Les notes d'avis de toutes les villes sont lissées vers la moyenne de Nice (texte de la méthode). L'auditeur la recalcule à partir des notes globales des agences de Nice publiées dans chaque dossier (`agregats-reference-nice.csv`), sans reprendre le paramètre publié.
- Comme pour Nice, chaque relevé de ville est engagé dans le journal GitHub de l'archivage (ligne « ENGAGEMENT relevé cannes/<date> »), puis tiré au sort le mardi avec la balise drand du même tour que Nice (20 agences au hasard ; aucune agence de l'éditeur n'est classée dans ces villes). Le premier mardi du mois, les deux IA (OpenAI, Gemini) examinent aussi le relevé tiré de chaque ville, avec un mandat propre (`config/mandate-v3-villes.md`) ; le mandat de Nice reste la version 2.
- Pas de dédoublonnage refait (le paquet anonymisé n'est publié que pour Nice), pas de comparateur gestion locative.
- Leurs relevés sont rangés hors de `snapshots/` : ils n'entrent ni dans le tirage au sort ni dans la comparaison entre relevés de Nice.

```
python3 -m auditor fetch --ville cannes                 # archive le dossier publié de Cannes (réseau)
python3 -m auditor run snapshots-villes/cannes/<date>   # recalcule ce relevé
```

## Trois dimensions, six statuts

Chaque rapport donne un statut séparé pour :

1. **les calculs et le texte de la méthode** :
   - *reproduction* : les notes publiées découlent-elles des données publiées, selon les règles que le site applique ?
   - *règles décrites* : le texte archivé avec le relevé décrit-il chaque règle appliquée ?
   - *contradictions encore présentes* : le texte affirme-t-il encore une règle contraire au calcul ? (contrôle par phrases répertoriées, pas une relecture complète)
   - *écarts antérieurs* : une version archivée antérieure du texte contredisait-elle le calcul ? Ces écarts restent publiés même après correction du texte. L'effet de chaque écart sur les notes et les rangs est mesuré.
2. **la vérification des données primaires** : les données d'entrée sont-elles exactes à leur source (plateformes d'avis, sites des agences, registre des entreprises) ?
3. **l'analyse des biais** : la méthode avantage-t-elle certaines agences, dont celles de l'éditeur ?

Une reproduction conforme ne dit rien des autres statuts. En particulier, des données falsifiées de façon cohérente avant leur export ne se voient pas au recalcul : seuls les contrôles à la source et la comparaison entre relevés successifs peuvent les révéler (tests `CoordinatedForgery`).

## Reproduire un audit (sans clé d'API, sans réseau)

Python 3.10 ou plus récent, bibliothèque standard uniquement.

```
git clone https://github.com/thomasgestioncassini/nice-agencies-open-audit
cd nice-agencies-open-audit
python3 -m auditor run snapshots/<date>        # recalcule un relevé archivé, écrit reports/<id>/
python3 -m auditor verify reports/<id>         # vérifie les empreintes du rapport et du relevé
python3 -m auditor draw snapshots/<date>       # balise drand du tour fixé à l'archivage (réseau)
python3 -m unittest -v                         # tests, dont les altérations volontaires
```

Pour archiver le relevé publié en ce moment : `python3 -m auditor fetch` (seule commande qui utilise le réseau).

Détails : [docs/reproduction.md](docs/reproduction.md). Règles que le texte de la méthode ne précise pas : [docs/interpretations.md](docs/interpretations.md). Arbitrages de la phase C (constats contestés, priorités de la revue ChatGPT) : [docs/arbitrages-phase-c.md](docs/arbitrages-phase-c.md). Ce que l’audit établit et n’établit pas : [docs/portee-et-limites.md](docs/portee-et-limites.md). Clôture de la phase C, conditions et réserves : [docs/cloture-phase-c.md](docs/cloture-phase-c.md). Comparateur gestion locative (recalcul G1.2) : [docs/gestion.md](docs/gestion.md).

## Contenu

- `auditor/` : téléchargement et archivage, contrôles de cohérence, recalcul, comparaison, échantillonnage, rapport.
- `config/` : méthodes v5 et v6 recopiées du texte public (la v6, du 18/11/2026, s’applique aux relevés qui l’annoncent), règles de l'auditeur (tolérances, échantillonnage), règles établies par lecture du code.
- `snapshots/<date>/` : relevés archivés (gzip) avec empreintes SHA-256, URL et heure UTC de téléchargement.
- `reports/<id>/` : rapports (`report.json`, `report.md`, `calculations.csv`, `anomalies.json`, `manifest.json`).
- `tests/` : tests automatisés.

## Signaler une erreur

Ouvrez une issue sur ce dépôt. Une contestation ne modifie jamais une note : l'auditeur peut seulement publier une recommandation de correction.
