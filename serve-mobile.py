"""Serve this site's static dist folder for the owner's home Wi-Fi preview."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import functools

class SiteHandler(SimpleHTTPRequestHandler):
    def list_directory(self, path):
        self.send_error(403, 'Directory listing disabled')
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache')
        self.send_header('X-Content-Type-Options', 'nosniff')
        super().end_headers()

if __name__ == '__main__':
    root=Path(__file__).resolve().parent/'dist'
    ThreadingHTTPServer(('0.0.0.0',8766),functools.partial(SiteHandler,directory=str(root))).serve_forever()
