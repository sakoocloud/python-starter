import os
from wsgiref.simple_server import make_server


def app(environ, start_response):
    path = environ["PATH_INFO"]
    if path == "/":
        status, body = "200 OK", b"Hello from Python on SakooCloud!\n"
    elif path == "/healthz":
        status, body = "200 OK", b"ok\n"
    else:
        status, body = "404 Not Found", b"Not found\n"

    start_response(status, [
        ("Content-Type", "text/plain; charset=utf-8"),
        ("Content-Length", str(len(body))),
    ])
    return [body]


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    with make_server("0.0.0.0", port, app) as server:
        server.serve_forever()
