import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from guide_layout import getting_started


class GuideLayoutTests(unittest.TestCase):
    def test_imports_selected_sections_verbatim(self):
        requirements = '## Requirements\n\nRuntime requirement\n\n---\n\n'
        quick = (
            '## Quick start\n\n### Upstream heading\n\n'
            'Catalog refreshes follow the upstream policy.\n\n'
            '```sh\n## Example comment\n```\n'
        )
        readme = (
            '# Project\n' + requirements + '## Other topic\nSkip this.\n'
            + quick + '## Supported Extensions\nSkip this too.\n'
        )
        self.assertEqual(getting_started(readme), requirements + quick)
