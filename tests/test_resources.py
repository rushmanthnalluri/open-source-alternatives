import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import resources


class ResourceTests(unittest.TestCase):
    def setUp(self):
        self.api = {'kind':'api','category':'Weather','name':'Example','url':'https://example.org/docs','description':'Weather forecast','auth':'No','https':'Yes','cors':'Yes'}
        self.app = {'kind':'app','category':'Weather','name':'Other','url':'https://example.org/app','description':'Weather display'}
        self.raw = {k:v for k,v in self.api.items() if k != 'kind'}

    def test_api_filters_exclude_other_kinds(self):
        self.assertEqual(resources.select([self.api,self.app],'weather',no_auth=True,https=True,cors=True), [self.api])

    def test_unknown_cors_excluded(self):
        self.assertEqual(resources.select([{**self.api,'cors':'Unknown'}],cors=True),[])

    def test_api_filter_nonapi_type_invalid(self):
        with self.assertRaises(ValueError): resources.select([self.app],kind='app',no_auth=True)

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError): resources.validate_rows([self.raw,self.raw],'api')

    def test_invalid_auth_rejected(self):
        with self.assertRaises(ValueError): resources.validate_rows([{**self.raw,'auth':'anything'}],'api')

    def test_non_https_url_rejected(self):
        with self.assertRaises(ValueError): resources.validate_rows([{**self.raw,'url':'http://example.org'}],'api')

    def test_credential_url_rejected(self):
        with self.assertRaises(ValueError): resources.validate_rows([{**self.raw,'url':'https://name:secret@example.org'}],'api')

    def test_provider_checked_pirate_weather_requires_key(self):
        rows = resources.load_all()
        self.assertEqual(resources.select(rows, 'pirate weather', kind='api', no_auth=True), [])
        matches = resources.select(rows, 'pirate weather', kind='api')
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]['auth'], 'apiKey')
        self.assertEqual(matches[0]['upstream_auth'], 'No')
        self.assertEqual(matches[0]['evidence'], 'https://docs.pirateweather.net/en/latest/API/#api-key')

    def test_open_meteo_noncommercial_caveat(self):
        rows = resources.load_all()
        matches = resources.select(rows, 'open-meteo', kind='api', category='Weather', no_auth=True)
        forecast = next(r for r in matches if r['name'] == 'Open-Meteo')
        self.assertIn('noncommercial', forecast['caution'])
        self.assertIn('subscription', forecast['caution'])
        self.assertEqual(forecast['evidence'], 'https://open-meteo.com/en/pricing')

    def test_data_integrity(self):
        rows=resources.load_all()
        for kind in ('app','service','api','directory'):
            self.assertTrue(any(r['kind']==kind for r in rows))
        self.assertEqual(resources.render(rows),(resources.RESOURCE/'README.md').read_text(encoding='utf-8'))

if __name__=='__main__': unittest.main()
