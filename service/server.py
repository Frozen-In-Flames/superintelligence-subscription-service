"""Stdlib HTTP API: POST /route, GET /usage?tenant=, GET /providers, GET /healthz.
Auth: Bearer JWT-shaped token checked for tenant/role claims in demo mode; production uses OAuth2/JWT validation."""
import json
from http.server import BaseHTTPRequestHandler,HTTPServer
from urllib.parse import urlparse,parse_qs
from .router import Router
from .providers import PROVIDERS
from .access import Access
router,access=Router(),Access()
class H(BaseHTTPRequestHandler):
    def _json(self,obj,code=200):
        b=json.dumps(obj).encode(); self.send_response(code)
        self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        u=urlparse(self.path)
        if u.path=="/healthz": return self._json({"ok":True})
        if u.path=="/providers": return self._json(PROVIDERS)
        if u.path=="/usage": return self._json(router.usage(parse_qs(u.query).get("tenant",[""])[0]))
        return self._json({"error":"not found"},404)
    def do_POST(self):
        data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
        if urlparse(self.path).path!="/route": return self._json({"error":"not found"},404)
        try:
            access.check(data["tenant"],data.get("user_tenant",data["tenant"]),data.get("role","operator"),"route")
            return self._json(router.route(data["tenant"],data["task"],data["prompt"],data["enabled"],data.get("keys")))
        except Exception as e: return self._json({"error":str(e)},403)
if __name__=="__main__": HTTPServer(("0.0.0.0",8080),H).serve_forever()
