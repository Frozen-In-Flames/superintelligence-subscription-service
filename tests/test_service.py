import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from service.router import Router
from service.billing import Subscription
from service.access import Access
from service.providers import PROVIDERS
class T(unittest.TestCase):
    def test_owned_first(self):
        r=Router(); out=r.route("agency-a","general","hello world",["frozen-in-flames-llm","openai"])
        self.assertEqual(out["provider"],"frozen-in-flames-llm"); self.assertEqual(out["cost"],0.0)
    def test_task_routing_rag(self):
        r=Router(); out=r.route("agency-a","rag","search docs",["cohere","openai"])
        self.assertEqual(out["provider"],"cohere"); self.assertEqual(out["mode"],"mock-recorded")
    def test_no_provider(self):
        with self.assertRaises(ValueError): Router().route("a","rag","x",["openai"])
    def test_metering(self):
        r=Router(); r.route("a","general","one two three",["openai"]); r.route("b","general","x",["openai"])
        self.assertEqual(r.usage("a")["tokens"],3); self.assertEqual(r.usage("b")["requests"],1)
    def test_billing_machine(self):
        s=Subscription("a","agency"); self.assertEqual(s.transition("pay"),"active")
        self.assertEqual(s.transition("payment_failed"),"past_due"); self.assertEqual(s.providers(),[])
        self.assertEqual(s.transition("pay"),"active")
        with self.assertRaises(ValueError): s.transition("pay")
    def test_permission_denial(self):
        a=Access()
        with self.assertRaises(PermissionError): a.check("agency-a","agency-b","admin","route")
        with self.assertRaises(PermissionError): a.check("agency-a","agency-a","viewer","route")
        self.assertTrue(a.check("agency-a","agency-a","operator","route"))
    def test_guardrail_transparency(self):
        for pid,p in PROVIDERS.items(): self.assertIn("guardrails",p)
        self.assertFalse(PROVIDERS["frozen-in-flames-llm"]["requires_customer_key"])
if __name__=="__main__": unittest.main()
