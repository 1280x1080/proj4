# local range proxy: http://127.0.0.1:8765/<driveid> -> Drive download in bounded chunks (via https_proxy)
import http.server, socketserver, urllib.request, ssl, re
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
TOT = {}
def fetch(fid, a, b):
    req = urllib.request.Request(f'https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t')
    req.add_header('Range', f'bytes={a}-{b}')
    return urllib.request.urlopen(req, context=ctx, timeout=60)
def total(fid):
    if fid not in TOT:
        r = fetch(fid, 0, 0); TOT[fid] = int(r.headers['Content-Range'].split('/')[1]); r.read()
    return TOT[fid]
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def do_HEAD(self): self.go(False)
    def do_GET(self): self.go(True)
    def go(self, body):
        fid = self.path.strip('/'); T = total(fid)
        m = re.match(r'bytes=(\d+)-(\d*)', self.headers.get('Range') or 'bytes=0-')
        a = int(m.group(1)); b = int(m.group(2)) if m.group(2) else T - 1
        self.send_response(206)
        self.send_header('Content-Range', f'bytes {a}-{b}/{T}'); self.send_header('Content-Length', str(b - a + 1))
        self.send_header('Accept-Ranges', 'bytes'); self.send_header('Content-Type', 'video/quicktime')
        self.send_header('Connection', 'close'); self.end_headers()
        if not body: return
        try:
            p = a
            while p <= b:
                q = min(b, p + (8 << 20) - 1); up = fetch(fid, p, q)
                while True:
                    d = up.read(1 << 16)
                    if not d: break
                    self.wfile.write(d); p += len(d)
        except Exception: pass
    def log_message(self, *a): pass
class S(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
S(('127.0.0.1', 8765), H).serve_forever()
