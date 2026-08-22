import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
import sys


def run_server():
    default_host = os.environ.get("HOST", "0.0.0.0")
    default_port = int(os.environ.get("PORT", "8081"))

    parser = argparse.ArgumentParser(description="Exala Static File Server")
    parser.add_argument(
        "--host", default=default_host, help=f"Host address (default: {default_host})"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=default_port,
        help=f"Port number (default: {default_port})",
    )

    args = parser.parse_args()

    base_dir = os.path.dirname(os.path.abspath(__file__))
    public_dir = os.path.join(base_dir, "public")

    if not os.path.exists(public_dir):
        print(f"Error: Directory '{public_dir}' does not exist.", file=sys.stderr)
        sys.exit(1)

    handler_class = partial(SimpleHTTPRequestHandler, directory=public_dir)

    server_address = (args.host, args.port)
    httpd = ThreadingHTTPServer(server_address, handler_class)

    print(
        f"Serving HTTP on {args.host} port {args.port} (http://{args.host}:{args.port}/) from '{public_dir}'..."
    )
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        httpd.server_close()


if __name__ == "__main__":
    run_server()
