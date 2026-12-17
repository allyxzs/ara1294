import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import demo, simulate
from .web import HTML
PORT=12940
class H(BaseHTTPRequestHandler):
    def _send(self,code,body,ct="application/json"):
        b=body.encode() if isinstance(body,str) else json.dumps(body).encode()
        self.send_response(code);self.send_header("Content-Type",ct)
        self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": self._send(200,HTML,"text/html; charset=utf-8")
        elif self.path=="/api/health": self._send(200,{"ok":True,"agente":"ara1294","porta":PORT})
        elif self.path=="/api/demo": self._send(200,demo())
        else: self._send(404,{"error":"not found"})
    def do_POST(self):
        if self.path!="/api/simulate": return self._send(404,{"error":"not found"})
        try:
            n=int(self.headers.get("Content-Length",0))
            self._send(200,simulate(json.loads(self.rfile.read(n) or b"{}")))
        except Exception as e: self._send(400,{"error":str(e)})
    def log_message(self,*a): pass
def serve(port=PORT):
    print(f"ARA 1294 http://127.0.0.1:{port}")
    ThreadingHTTPServer(("127.0.0.1",port),H).serve_forever()
