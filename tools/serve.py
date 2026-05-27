"""Serve the static Fractional Visualizer app with the Python standard library."""

from __future__ import annotations

import argparse
import functools
import http.server
import socket
import socketserver
import webbrowser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


def available_port(start: int) -> int:
    port = start
    while port < start + 100:
      with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
          try:
              sock.bind(("127.0.0.1", port))
          except OSError:
              port += 1
              continue
          return port
    raise RuntimeError("Could not find an available local port.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve Fractional Visualizer locally.")
    parser.add_argument("--port", type=int, default=8000, help="Preferred local port.")
    parser.add_argument("--no-browser", action="store_true", help="Do not open a browser tab.")
    args = parser.parse_args()

    port = available_port(args.port)
    handler = functools.partial(QuietHandler, directory=str(ROOT))

    with socketserver.ThreadingTCPServer(("127.0.0.1", port), handler) as server:
        url = f"http://127.0.0.1:{port}/"
        print(f"Serving Fractional Visualizer at {url}")
        if not args.no_browser:
            webbrowser.open(url)
        server.serve_forever()


if __name__ == "__main__":
    main()
