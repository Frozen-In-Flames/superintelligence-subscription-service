import unittest,pathlib,re
html=pathlib.Path('web/index.html').read_text()
class A(unittest.TestCase):
    def test_lang(self): self.assertIn('lang="en"',html)
    def test_labels(self): self.assertGreaterEqual(html.count('<label'),2)
    def test_skip_link(self): self.assertIn('Skip to main content',html)
    def test_focus_visible(self): self.assertIn(':focus',html)
    def test_live_region(self): self.assertIn('aria-live',html)
    def test_title(self): self.assertIn('<title>',html)
if __name__=="__main__": unittest.main()
