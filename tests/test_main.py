import threading
import urllib.error
import urllib.request
from http.server import HTTPServer

from app.main import Handler, add, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_health():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}"
    assert urllib.request.urlopen(url + "/health").read() == b"ok"
    try:
        urllib.request.urlopen(url + "/nope")
        raise AssertionError("expected 404")
    except urllib.error.HTTPError as e:
        assert e.code == 404
    server.shutdown()
