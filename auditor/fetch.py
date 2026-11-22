"""Téléchargement et archivage des exports publics du site audité.

Seuls des fichiers de données sont téléchargés ; aucun script du site n'est exécuté (le recalcul.py publié par le site est
archivé comme document, jamais lancé). Chaque fichier est vérifié (taille, encodage, en-têtes), puis archivé avec son
empreinte SHA-256, son URL et l'heure UTC du téléchargement.
"""
from __future__ import annotations

import datetime as dt
import gzip
import hashlib
import json
import shutil
import urllib.request
from pathlib import Path

BASE = 'https://meilleures-agences-immo-cotedazur.fr'    # ancien domaine meilleure-agence-nice.fr jusqu'au 21/11/2026
FILES = {
    'parametres.json': '/methode/reproduction/parametres.json',
    'agences.csv': '/methode/reproduction/agences.csv',
    'avis-elementaires.csv': '/methode/reproduction/avis-elementaires.csv',
    'agregats-plateformes.csv': '/methode/reproduction/agregats-plateformes.csv',
    'criteres-sites.csv': '/methode/reproduction/criteres-sites.csv',
    'sources-agences.csv': '/methode/reproduction/sources-agences.csv',
    'lectures.csv': '/methode/reproduction/lectures.csv',                              # journal des lectures (v5.7 du site)
    'relectures-exceptionnelles.csv': '/methode/reproduction/relectures-exceptionnelles.csv',
    'classement-notes.txt': '/classement-notes.txt',
    'methode-details.html': '/methode/details/',
    'calcul.zip': '/methode/code/meilleure-agence-nice-calcul.zip',   # données anonymisées (dédoublonnage, V-14)
    # comparateur gestion locative (méthode G1.2, publié le 18/11/2026) : recalculé par auditor/gestion.py
    'gestion-parametres.json': '/methode/gestion-locative/reproduction/parametres.json',
    'gestion-agences.csv': '/methode/gestion-locative/reproduction/agences.csv',
    'gestion-avis.csv': '/methode/gestion-locative/reproduction/avis.csv',
    'gestion-criteres.csv': '/methode/gestion-locative/reproduction/criteres.csv',
    'gestion-methode.html': '/methode/gestion-locative/',
}
OPTIONAL = {'sources-agences.csv', 'calcul.zip', 'lectures.csv', 'relectures-exceptionnelles.csv',
            'gestion-parametres.json', 'gestion-agences.csv', 'gestion-avis.csv', 'gestion-criteres.csv', 'gestion-methode.html'}          # export ajouté le 15/11/2026 : absent des relevés antérieurs
# Autres villes (dossiers publiés depuis le 22/11/2026) : classement vente seul, sans comparateur gestion locative ni paquet
# anonymisé ; la moyenne de Nice, vers laquelle leurs notes d'avis sont lissées, est recalculée avec agregats-reference-nice.csv
VILLES = ('cannes', 'antibes', 'cagnes-sur-mer', 'menton', 'grasse')
FILES_VILLE = {n: (p.replace('/methode/reproduction/', '/methode/reproduction/{v}/') if p.startswith('/methode/reproduction/') else p)
               for n, p in FILES.items() if n in {'parametres.json', 'agences.csv', 'avis-elementaires.csv', 'agregats-plateformes.csv',
                                                   'criteres-sites.csv', 'sources-agences.csv', 'lectures.csv',
                                                   'relectures-exceptionnelles.csv', 'methode-details.html'}}
FILES_VILLE['agregats-reference-nice.csv'] = '/methode/reproduction/{v}/agregats-reference-nice.csv'
MAX_BYTES = 50 * 1024 * 1024                # limite de taille par fichier
TIMEOUT = 60
UA = 'nice-agencies-open-audit (+https://github.com/thomasgestioncassini/nice-agencies-open-audit)'


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


BINARY = {'calcul.zip'}                     # archive ZIP : vérifiée comme ZIP, pas comme texte


def download(url: str, dest: Path) -> dict:
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Cache-Control': 'no-cache'})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        status = r.status
        data = r.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError(f'{url} : fichier plus grand que la limite ({MAX_BYTES} octets)')
    if dest.name in BINARY:
        if not data.startswith(b'PK'):
            raise ValueError(f'{url} : ce n’est pas une archive ZIP')
    else:
        data.decode('utf-8')                 # rejette un fichier qui n'est pas du texte UTF-8
    dest.write_bytes(data)
    return {'url': url, 'http_status': status, 'bytes': len(data)}


def fetch(out_dir: Path, base: str = BASE, ville: str | None = None) -> dict:
    """Télécharge les exports dans out_dir/inputs et renvoie le manifeste des entrées (ville : dossier d'une autre ville)."""
    inp = out_dir / 'inputs'
    inp.mkdir(parents=True, exist_ok=True)
    started = dt.datetime.now(dt.timezone.utc)
    files, errors = {}, []
    files_def = {n: p.format(v=ville) for n, p in FILES_VILLE.items()} if ville else FILES
    for name, path in files_def.items():
        url = f'{base}{path}?audit={int(started.timestamp())}'   # contourne un cache intermédiaire ; URL exacte archivée
        try:
            info = download(url, inp / name)
            info['sha256'] = sha256(inp / name)
            info['fetched_utc'] = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
            files[name] = info
        except Exception as e:                # noqa: BLE001 — toute erreur est archivée, jamais ignorée
            (errors if name not in OPTIONAL else errors).append({'file': name, 'url': url, 'error': f'{type(e).__name__}: {e}'})
    return {'started_utc': started.isoformat(timespec='seconds'), 'base': base, 'ville': ville, 'files': files, 'errors': errors}


def archive(src_dir: Path, snap_dir: Path) -> dict:
    """Copie compressée (gzip, déterministe) des entrées dans snapshots/<date>/ ; renvoie les empreintes."""
    snap_dir.mkdir(parents=True, exist_ok=True)
    out = {}
    for p in sorted(src_dir.iterdir()):
        dest = snap_dir / (p.name + '.gz')
        with open(p, 'rb') as f, open(dest, 'wb') as raw:
            with gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as g:
                shutil.copyfileobj(f, g)
        out[p.name] = {'sha256': sha256(p), 'archive': dest.name, 'archive_sha256': sha256(dest)}
    return out


def restore(snap_dir: Path, dest: Path) -> dict:
    """Décompresse un relevé archivé et vérifie chaque empreinte contre le manifeste du relevé."""
    manifest = json.loads((snap_dir / 'manifest.json').read_text(encoding='utf-8'))
    dest.mkdir(parents=True, exist_ok=True)
    bad = []
    for name, info in manifest['inputs'].items():
        with gzip.open(snap_dir / info['archive'], 'rb') as g:
            (dest / name).write_bytes(g.read())
        if sha256(dest / name) != info['sha256']:
            bad.append(name)
    if bad:
        raise ValueError(f'empreinte SHA-256 différente du manifeste pour : {", ".join(bad)}')
    return manifest
