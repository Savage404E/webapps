from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parent


class WebappsHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        clean_path = urlparse(path).path
        candidate = (ROOT / clean_path.lstrip("/")).resolve()
        try:
            candidate.relative_to(ROOT)
        except ValueError:
            return str(ROOT / "index.html")

        if candidate.is_dir():
            index = candidate / "index.html"
            if index.exists():
                return str(index)

        if candidate.exists():
            return str(candidate)

        return str(ROOT / "index.html")


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8000), WebappsHandler).serve_forever()
