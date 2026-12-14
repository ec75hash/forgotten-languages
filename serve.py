"""Offline archive reader. Run from a clone with Python 3.9 or later."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import unquote, urlsplit
import argparse

ROOT = Path(__file__).resolve().parent
PAGES = {'index.html', 'reader.html', 'files.html', 'INDEX.md', 'README.md'}
FOLDERS = {'research', 'data', 'tables'}

class Archive(SimpleHTTPRequestHandler):
    def do_GET(self):
        host = self.headers.get('Host', '').split(':', 1)[0].lower()
        if host not in ('127.0.0.1', 'localhost'):
            self.send_error(403)
            return
        super().do_GET()

    def do_HEAD(self):
        if self.headers.get('Host', '').split(':', 1)[0].lower() not in ('127.0.0.1', 'localhost'):
            self.send_error(403)
            return
        super().do_HEAD()

    def translate_path(self, path):
        rel = unquote(urlsplit(path).path).lstrip('/') or 'index.html'
        parts = rel.split('/')
        if (any(not s or s.startswith('.') or '\\' in s or '\0' in s for s in parts)
                or (rel not in PAGES and parts[0] not in FOLDERS)):
            return str(ROOT / '.disabled-archive-path')
        p = (ROOT / rel).resolve()
        if not p.is_relative_to(ROOT) or p != ROOT / rel or not p.is_file():
            return str(ROOT / '.disabled-archive-path')
        return str(p)

    def list_directory(self, path):
        self.send_error(404)
        return None

    def guess_type(self, path):
        if str(path).endswith('.gz'):
            return 'application/gzip'
        return {'.html': 'text/html', '.json': 'application/json',
                '.tsv': 'text/tab-separated-values', '.csv': 'text/csv'}.get(
                    Path(path).suffix, 'text/plain') + '; charset=utf-8'

    def end_headers(self):
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Cross-Origin-Resource-Policy', 'same-origin')
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--port', type=int, default=8765, help='Choose 0 for a free local port.')
    with ThreadingHTTPServer(('127.0.0.1', cli.parse_args().port), Archive) as server:
        print('Open http://127.0.0.1:%d/   Stop with Ctrl+C' % server.server_port, flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
