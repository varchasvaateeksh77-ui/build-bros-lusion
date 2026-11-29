from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlsplit,unquote
import os,re,json,sys
folder=Path(__file__).resolve().parent/'dist'
os.chdir(folder)
ONLINE='--fetch' in sys.argv
class Handler(SimpleHTTPRequestHandler):
 def end_headers(self):
  self.send_header('Content-Security-Policy',"default-src 'self' data: blob:; script-src 'self' 'unsafe-inline' 'unsafe-eval' blob:; style-src 'self' 'unsafe-inline'; worker-src 'self' blob:; connect-src 'self' blob:; frame-src 'none'; object-src 'none'; form-action 'self';")
  self.send_header('X-Robots-Tag','noindex, nofollow')
  super().end_headers()
 def do_GET(self):
  path=re.sub('/+','/',urlsplit(self.path).path)
  self.path=path
  loc=folder/path.strip('/')
  pat=r'/assets/(?:textures|models|audios|sprites|images|fonts)/[A-Za-z0-9_/.-]+\.(?:png|jpeg|jpg|webp|exr|buf|mp3|m4a|ogg|wav|woff2?|svg|json)'
  if ONLINE and not loc.exists() and re.fullmatch(pat,path) and '..' not in path and not path.startswith(('/assets/textures/reel/','/assets/team/')):
   for origin in ('https://lusion.co','https://lusion.dev'):
    try:
     with urlopen(origin+path,timeout=8) as u:
      if u.headers.get('Content-Type','').startswith('text/html'):continue
      data=u.read(24_000_001)
      if len(data)>24_000_000:break
      loc.parent.mkdir(exist_ok=True,parents=True);loc.write_bytes(data);break
    except Exception:pass
  return super().do_GET()
ThreadingHTTPServer(('127.0.0.1',8769),Handler).serve_forever()
