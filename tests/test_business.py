"""Check the bilingual service and contact paths without external dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, filename):
        super().__init__()
        self.tags = []
        self.feed((ROOT / filename).read_text(encoding='utf-8'))

    def handle_starttag(self, name, attrs):
        self.tags.append((name, dict(attrs)))

    def ids(self):
        return {attrs['id'] for _, attrs in self.tags if 'id' in attrs}


class BusinessTests(unittest.TestCase):
    def test_service_inquiries_have_bilingual_options(self):
        options = {a['value'] for tag, a in Page('contact.html').tags
                   if tag == 'option' and a.get('data-en') and a.get('data-es')}
        linked = set()
        for name in ['index.html', 'about.html', 'services.html']:
            for tag, attrs in Page(name).tags:
                if tag == 'a':
                    destination = urlsplit(attrs['href'])
                    if destination.path == 'contact.html':
                        linked.update(parse_qs(destination.query).get('service', []))
        self.assertEqual(options, linked)
        self.assertEqual(options, {
            'general', 'automation', 'operations', 'markets', 'locations',
            'support', 'analytics', 'digital', 'evaluation', 'construction',
        })

    def test_service_scope(self):
        offerings = {a['id'] for tag, a in Page('services.html').tags
                     if tag == 'article' and a.get('class') == 'offering'}
        self.assertEqual(offerings, {
            'automation', 'operations', 'markets', 'locations', 'support', 'construction',
        })
        for page in ROOT.glob('*.html'):
            content = page.read_text(encoding='utf-8').lower()
            for phrase in ('business intelligence', 'business diagnostic',
                           'business performance diagnostic',
                           'profitability', 'profit margins',
                           'inteligencia de negocios', 'diagnóstico empresarial',
                           'rentabilidad', 'márgenes de ganancia'):
                with self.subTest(page=page.name, phrase=phrase):
                    self.assertNotIn(phrase, content)

    def test_services_and_sector_scope(self):
        services = Page('services.html')
        headings = {(a['data-en'], a['data-es']) for tag, a in services.tags
                    if tag in ('h2', 'h3', 'span') and a.get('data-en')}
        for pair in [('Business consulting and analytics', 'Consultoría y análisis empresarial'),
                     ('Custom applications', 'Aplicaciones a medida'),
                     ('Monthly analytics reports', 'Informes mensuales de análisis'),
                     ('Preliminary construction planning', 'Planificación preliminar de obra')]:
            self.assertIn(pair, headings)
        construction = next(a for tag, a in Page('contact.html').tags
                            if tag == 'option' and a['value'] == 'construction')
        for attr in ('data-en', 'data-es'):
            self.assertIn('Ecuador', construction[attr])

    def test_internal_fragments(self):
        pages = {p.name: Page(p.name) for p in ROOT.glob('*.html')}
        for filename, page in pages.items():
            for tag, attrs in page.tags:
                if tag != 'a':
                    continue
                dest = urlsplit(attrs.get('href', ''))
                if dest.scheme or dest.netloc or not dest.fragment:
                    continue
                target = dest.path or filename
                if target in pages:
                    self.assertIn(dest.fragment, pages[target].ids(), (filename, attrs['href']))

    def test_public_market_examples(self):
        home = Page('index.html')
        links = {a.get('href') for tag, a in home.tags if tag == 'a'}
        catalogue = (ROOT / 'js/projects.js').read_text(encoding='utf-8')
        for destination in ('https://jayjayanton.github.io/atlas-litoral/#campana',
                            'https://jayjayanton.github.io/atlas-quito/arquitectura.html'):
            self.assertIn(destination, links)
            self.assertIn(destination, catalogue)
        self.assertIn('contact.html?service=markets', links)
        self.assertIn('market-intelligence', home.ids())

    def test_inventory_example(self):
        home = Page('index.html')
        controls = {a['aria-controls'] for tag, a in home.tags
                    if tag == 'button' and 'aria-pressed' in a}
        self.assertEqual(controls, {'deliveries', 'stock-weeks', 'stock-cost'})
        self.assertTrue(controls <= home.ids())
        self.assertTrue(any('Fictional data' in a.get('data-en', '') and
                            'Datos ficticios' in a.get('data-es', '') for _, a in home.tags))
