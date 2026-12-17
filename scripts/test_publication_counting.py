"""Publication links must never change the research-trend population."""
import csv
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from build_catalogue import ROOT, OUTPUT, build


def catalogue(outputs):
    return json.loads(outputs[OUTPUT].split(' = ', 1)[1].rstrip(';\n'))


class PublicationCountingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outputs, _ = build()
        cls.data = catalogue(cls.outputs)

    def test_scope_matches_task(self):
        scopes = {t['id']: t['scope'] for t in self.data['tasks']}
        for paper in self.data['papers']:
            self.assertEqual(paper['catalogueScope'], scopes[paper['task']], paper['id'])

    def test_figure_lookup(self):
        with (ROOT / 'data/figure4-index.csv').open(encoding='utf8') as f:
            timeline = {r['figure_label']: r['citation_key'] for r in csv.DictReader(f)}
        papers = self.data['papers']
        self.assertEqual(len(timeline), 114)
        self.assertEqual({p['figure4']: p['id'] for p in papers if 'figure4' in p}, timeline)
        self.assertEqual({n for p in papers for n in p['figures']}, set(range(5, 27)))
        self.assertTrue(all(p['citation'] and p['focus'] for p in papers))

    def test_removing_relationships_leaves_statistics_unchanged(self):
        original_read = Path.read_text

        def read_without_history(path, *args, **kwargs):
            if path == ROOT / 'data/publication-history.json':
                return '{}'
            return original_read(path, *args, **kwargs)

        with patch.object(Path, 'read_text', read_without_history):
            unlinked, _ = build()
        for name in ['coverage.csv', 'timeline.csv']:
            path = ROOT / 'docs/assets' / name
            self.assertEqual(self.outputs[path], unlinked[path])
        self.assertEqual(self.data['studyCount'], catalogue(unlinked)['studyCount'])
        self.assertTrue(all(not p['relatedPublications'] for p in catalogue(unlinked)['papers']))

    def test_semclip_extension_is_linked_and_counted_separately(self):
        papers = {p['id']: p for p in self.data['papers']}
        for source, target in [('jin2024semclip', 'jin2026semclip2'),
                               ('jin2026semclip2', 'jin2024semclip')]:
            p = papers[source]
            self.assertTrue(p['isStudyRepresentative'])
            self.assertIsNone(p['countedWith'])
            self.assertIn(target, [r['id'] for r in p['relatedPublications']])

    def test_external_predecessor_is_linked_without_a_catalogue_entry(self):
        papers = {p['id']: p for p in self.data['papers']}
        self.assertNotIn('yang2018ganopc', papers)
        version, = papers['yang2020ganopc']['relatedPublications']
        self.assertEqual(version['url'], 'https://doi.org/10.1109/dac.2018.8465816')
        self.assertEqual(version['venueBadge'], 'DAC 2018')
        entry = self.outputs[ROOT/'papers/artifacts.md'].split('id="yang2020ganopc"', 1)[1].split('\n- <a id=', 1)[0]
        self.assertIn('href="'+version['url']+'"', entry)
        self.assertNotIn('#yang2018ganopc', entry)

    def test_explicit_counting_markers_match_statistical_exclusions(self):
        selection = json.loads((ROOT / 'data/research-groups.json').read_text(encoding='utf-8'))
        marked = {p['id']: p['countedWith'] for p in self.data['papers'] if p['countedWith']}
        self.assertEqual(marked, selection['countedWith'])
        self.assertEqual(set(marked), {p['id'] for p in self.data['papers'] if not p['isStudyRepresentative']})
        for p in self.data['papers']:
            entry = self.outputs[ROOT / 'papers' / (p['scope'] + '.md')].split(
                '- <a id="' + p['id'] + '"></a>', 1)[1].split('\n- <a id=', 1)[0].split('\n## ', 1)[0]
            self.assertEqual('alt="Trends: Counted with ' in entry, bool(p['countedWith']))


if __name__ == '__main__':
    unittest.main()
