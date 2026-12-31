"""Exercise real library derivations in isolation, including failed edits."""
import tempfile
import unittest
from pathlib import Path

from mathci import Library, dump, read


DRAFTS = Path(__file__).parent / 'library' / 'drafts'


class Foundations(unittest.TestCase):
    def library(self, *ids):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        lib = Library(tmp.name)
        pending = list(ids)
        while pending:
            name = pending.pop() + '.json'
            if (lib.docs / name).exists():
                continue
            doc = read(DRAFTS / name)
            dump(lib.docs / name, doc)
            pending.extend(doc.get('uses', []))
        rows, _ = lib.run()
        for key, row in rows.items():
            self.assertEqual(row['status'], 'VERIFIED', (key, row['message']))
            self.assertEqual(lib.active[key], 1)
        return lib

    def test_wrong_angle_sign_stops_icp_chain(self):
        lib = self.library('SE2.icpLoss', 'SE2.rightJac')
        original = read(DRAFTS / 'SE2.leftJac.json')
        wrong = dict(original, claims=[
            c.replace('==-ay', '==ay') for c in original['claims']
        ])
        rows, changed = lib.run(wrong)
        chain = {'SE2.leftJac', 'SE2.icp', 'SE2.icpLoss'}
        self.assertEqual(set(changed), chain)
        self.assertEqual(rows['SE2.leftJac']['reason'], 'counterexample')
        self.assertNotEqual(rows['SE2.leftJac']['witness']['ay'], '0')
        for key in ('SE2.icp', 'SE2.icpLoss'):
            self.assertEqual(rows[key]['status'], 'BLOCKED')
        self.assertTrue(all(lib.active[k] == 1 for k in chain))
        rows, changed = lib.run(original)
        self.assertEqual(set(changed), chain)
        self.assertTrue(all(lib.active[k] == 3 for k in chain))
        self.assertEqual(lib.active['SE2.rightJac'], 1)

    def test_missing_depth_stops_both_camera_consumers(self):
        lib = self.library('SLAM.reprojection', 'SLAM.scale', 'SLAM.plane')
        doc = read(DRAFTS / 'Jac.camera.json')
        doc['assume'].remove('Z>0')
        rows, changed = lib.run(doc)
        self.assertEqual(set(changed), {'Jac.camera', 'SLAM.scale', 'SLAM.reprojection'})
        self.assertEqual(rows['Jac.camera']['reason'], 'domain')
        self.assertEqual(rows['Jac.camera']['witness']['Z'], '0')
        self.assertEqual(rows['SLAM.scale']['status'], 'BLOCKED')
        self.assertEqual(rows['SLAM.reprojection']['status'], 'BLOCKED')
        self.assertEqual(rows['SLAM.plane']['status'], 'VERIFIED')

    def test_singular_normal_matrix(self):
        lib = self.library('LS.solve')
        doc = read(DRAFTS / 'LS.solve.json')
        doc['assume'].remove('det>0')
        rows, _ = lib.run(doc)
        self.assertEqual(rows['LS.solve']['reason'], 'domain')
        self.assertEqual(rows['LS.solve']['witness']['det'], '0')
        self.assertEqual(lib.active['LS.solve'], 1)
