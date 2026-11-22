"""Autres villes que Nice (Cannes, Antibes, Cagnes-sur-Mer, Menton, Grasse), auditées depuis le 22/11/2026.

Leurs notes d'avis sont lissées vers la moyenne de Nice : l'auditeur la recalcule à partir des notes globales des
agences de Nice publiées dans le dossier de la ville (agregats-reference-nice.csv), jamais à partir du paramètre publié.
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from auditor import fetch as F
from auditor.__main__ import SNAP_VILLES, all_manifests, method_for
from auditor.compare import compare
from auditor.recalculate import nice_average, read_csv, recalculate
from tests.helpers import POLICY, ROOT, latest_snapshot, needs_snapshot, restored, rows, write_rows


class Fichiers(unittest.TestCase):
    def test_dossier_de_chaque_ville(self):
        self.assertEqual(F.VILLES, ('cannes', 'antibes', 'cagnes-sur-mer', 'menton', 'grasse'))
        for name, path in F.FILES_VILLE.items():
            if name != 'methode-details.html':
                self.assertTrue(path.startswith('/methode/reproduction/{v}/'), path)
        self.assertIn('agregats-reference-nice.csv', F.FILES_VILLE)
        for absent in ('calcul.zip', 'gestion-agences.csv', 'classement-notes.txt'):
            self.assertNotIn(absent, F.FILES_VILLE)

    def test_releves_des_villes_hors_de_la_chaine_de_nice(self):
        """Les relevés des villes ne participent ni au tirage au sort ni à la comparaison entre relevés de Nice."""
        self.assertNotEqual(SNAP_VILLES, ROOT / 'snapshots')
        self.assertFalse(any(str(m['_dir']).startswith(str(SNAP_VILLES)) for m in all_manifests()))


@needs_snapshot
class MoyenneDeReference(unittest.TestCase):
    def setUp(self):
        self.tmp, self.data = restored(latest_snapshot())
        self.cfg = method_for(self.data)
        shutil.copy(self.data / 'agregats-plateformes.csv', self.data / 'agregats-reference-nice.csv')

    def tearDown(self):
        self.tmp.cleanup()

    def test_moyenne_recalculee_sur_les_agences_de_nice(self):
        attendu = nice_average(read_csv(self.data / 'agregats-reference-nice.csv'))
        # les notes globales de la ville elle-même ne doivent pas servir de référence
        head, data = rows(self.data / 'agregats-plateformes.csv')
        for r in data:
            r['note'] = '1'
        write_rows(self.data / 'agregats-plateformes.csv', head, data)
        self.assertEqual(recalculate(self.data, self.cfg)['m_ref'], attendu)

    def test_reference_alteree_detectee(self):
        """Une référence de Nice altérée change la moyenne recalculée, donc les notes : l'écart apparaît à la comparaison."""
        avant = compare(self.data, recalculate(self.data, self.cfg), POLICY)
        self.assertEqual(avant['notes']['divergente'], 0)
        head, data = rows(self.data / 'agregats-reference-nice.csv')
        for r in data:
            r['note'] = '5'
        write_rows(self.data / 'agregats-reference-nice.csv', head, data)
        apres = compare(self.data, recalculate(self.data, self.cfg), POLICY)
        self.assertGreater(apres['notes']['divergente'], 0)


class RelevesArchivesDesVilles(unittest.TestCase):
    def test_chaque_releve_archive_est_reproduit(self):
        """Dernier relevé archivé de chaque ville : notes et rangs publiés retrouvés exactement (aucun relevé : rien à vérifier)."""
        for v in F.VILLES:
            snaps = sorted(p for p in (SNAP_VILLES / v).glob('*') if (p / 'manifest.json').exists())
            if not snaps:
                continue
            with tempfile.TemporaryDirectory() as tmp, self.subTest(ville=v):
                d = Path(tmp)
                F.restore(snaps[-1], d)
                cmp_ = compare(d, recalculate(d, method_for(d)), POLICY)
                self.assertEqual(cmp_['notes']['divergente'], 0)
                self.assertEqual(cmp_['ranks_divergent'], 0)


class EngagementsDesVilles(unittest.TestCase):
    def test_ligne_d_une_ville_ignoree_pour_le_tirage_de_nice(self):
        """Une ligne ENGAGEMENT d'une ville, dans la même exécution d'archivage, ne remplace pas le relevé de Nice."""
        from auditor import commitment as C
        logs = ('2026-11-23T05:31:00Z ENGAGEMENT relevé 2026-11-23 · SHA-256 du manifeste ' + 'a' * 64 + ' · archivé x\n'
                '2026-11-23T05:32:00Z ENGAGEMENT relevé cannes/2026-11-23 · SHA-256 du manifeste ' + 'b' * 64 + ' · archivé x\n')
        run = {'id': 1, 'updated_at': '2026-11-23T05:40:00Z', 'repository': {'full_name': C.REPO},
               'path': C.WORKFLOW, 'conclusion': 'success', 'created_at': '2026-11-23T05:30:00Z', 'html_url': 'u'}

        def get(url, raw=False):
            if url.endswith('/logs'):
                return logs
            if '/jobs' in url:
                return {'jobs': [{'id': 9}]}
            if 'workflows/archive.yml/runs' in url:
                return {'workflow_runs': [run]}
            return run
        import datetime as dt
        deadline = dt.datetime(2026, 11, 24, 6, tzinfo=dt.timezone.utc).timestamp()
        eng = C.engagements_from_github('2026-11-23', deadline, get)
        self.assertEqual(list(eng), ['2026-11-23'])
        self.assertEqual(eng['2026-11-23']['sha256'], 'a' * 64)
        eng = C.engagements_from_github('2026-11-23', deadline, get, ville='cannes')
        self.assertEqual(list(eng), ['cannes/2026-11-23'])
        self.assertEqual(eng['cannes/2026-11-23']['sha256'], 'b' * 64)
        self.assertEqual(C.engagements_from_github('2026-11-23', deadline, get, ville='grasse'), {})


@needs_snapshot
class ExamenParLesIADesVilles(unittest.TestCase):
    """Examen par deux IA SIMULÉES (aucun appel réel) d'un relevé de ville : mandat v3, ville dans le paquet, tirage sans
    agence de l'éditeur."""

    def test_paquet_et_mandat_de_la_ville(self):
        from auditor import aiaudit
        from auditor.budget import Ledger
        from auditor.sampling import select
        from tests.test_ai_audit import MODELS, Recorder, output
        tmp, d = restored(latest_snapshot())
        out, broot = Path(tempfile.mkdtemp()), Path(tempfile.mkdtemp())
        try:
            cfg = method_for(d)
            res = recalculate(d, cfg)
            sources = {r['agence']: r for r in read_csv(d / 'sources-agences.csv')}
            sample = select([a for a in read_csv(d / 'agences.csv') if a['agence'] not in ('immovendu', 'gestion-cassini')],
                            {}, {'sampling': {**POLICY['sampling']}}, 'ab' * 32)
            self.assertNotIn('editeur', sample['agencies'].values())
            self.assertEqual(len(sample['agencies']), POLICY['sampling']['random_sample_size'])
            ctx = {'ville': 'cannes', 'site_url': 'https://meilleures-agences-immo-cotedazur.fr/cannes/', 'recalc': res,
                   'cfg': cfg, 'publisher': [], 'date_releve': '2026-11-23', 'sources': sources, 'criteria': {},
                   'sampling': sample, 'statuses': {'calculs_reproduction': 'conforme'}, 'findings': [],
                   'interpretations': [], 'calc_summary': {}, 'text_effects': {}}
            mandate = (ROOT / 'config' / 'mandate-v3-villes.md').read_text(encoding='utf-8')
            a, b = Recorder(output([])), Recorder(output([]))
            reg = lambda url: json.dumps({'results': []})
            ai = aiaudit.run(ctx, out, MODELS, mandate, Ledger(broot, MODELS, '2026-11'), 'test', {'A': a, 'B': b},
                             registry_get=reg, site_fetcher=lambda url: {'url': url, 'status': 'lu', 'text': 'x'})
            self.assertIn('autre que Nice', a.calls[0]['system'])
            self.assertIn('"ville":"Cannes"', a.calls[0]['user'])
            self.assertIn('/cannes/', a.calls[0]['user'])
            self.assertNotIn('comparateur_gestion', a.calls[0]['user'])
            self.assertIn(ai['ai_status'], ('complet', 'incomplet'))
        finally:
            tmp.cleanup()
            shutil.rmtree(out, ignore_errors=True)
            shutil.rmtree(broot, ignore_errors=True)
