import unittest,json,pathlib,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from service.adapters import build_request,parse_response
from service.uvp import UVP,BUNDLE
class A(unittest.TestCase):
    def test_contract_fixtures(self):
        for p in ["openai","anthropic","gemini","mistral","cohere"]:
            data=json.loads(pathlib.Path(f'tests/fixtures/{p}.json').read_text())
            self.assertEqual(parse_response(p,data),f"fixture {p}")
    def test_request_shapes(self):
        url,body,h=build_request("anthropic","hi","k"); self.assertIn("anthropic-version",h)
        url,body,h=build_request("gemini","hi","k"); self.assertIn("generateContent",url)
        url,body,h=build_request("cohere","hi","k"); self.assertEqual(body["model"],"command-r-plus")
    def test_uvp_bundle(self):
        self.assertEqual(len(UVP),6); self.assertIn("frozen-in-flames-llm",BUNDLE["includes"])
if __name__=="__main__": unittest.main()
