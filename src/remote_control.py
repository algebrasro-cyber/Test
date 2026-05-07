#!/usr/bin/env python3
"""
Remote control tool — server/client for authenticated remote command execution.

Usage:
  Server: python remote_control.py server [--host HOST] [--port PORT] [--token TOKEN]
  Client: python remote_control.py client --cmd CMD [--host HOST] [--port PORT] [--token TOKEN]
"""

import argparse
import hashlib
import hmac
import json
import socket
import subprocess
import sys

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 9000
BUFFER_SIZE = 4096
ENCODING = "utf-8"


def _hmac(token: str, message: str) -> str:
    return hmac.new(token.encode(ENCODING), message.encode(ENCODING), hashlib.sha256).hexdigest()


def _send(sock: socket.socket, payload: dict) -> None:
    data = json.dumps(payload).encode(ENCODING)
    sock.sendall(len(data).to_bytes(4, "big") + data)


def _recv(sock: socket.socket) -> dict:
    raw_len = _recvall(sock, 4)
    if not raw_len:
        raise ConnectionError("Connection closed")
    length = int.from_bytes(raw_len, "big")
    data = _recvall(sock, length)
    return json.loads(data.decode(ENCODING))


def _recvall(sock: socket.socket, n: int) -> bytes:
    buf = b""
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise ConnectionError("Connection closed mid-receive")
        buf += chunk
    return buf


# ---------------------------------------------------------------------------
# Server
# ---------------------------------------------------------------------------

def run_server(host: str, port: int, token: str) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((host, port))
        srv.listen(5)
        print(f"[server] listening on {host}:{port}")
        while True:
            conn, addr = srv.accept()
            print(f"[server] connection from {addr}")
            _handle(conn, token)


def _handle(conn: socket.socket, token: str) -> None:
    with conn:
        try:
            req = _recv(conn)
            cmd = req.get("cmd", "")
            sig = req.get("sig", "")
            if not hmac.compare_digest(sig, _hmac(token, cmd)):
                _send(conn, {"ok": False, "error": "authentication failed"})
                return
            result = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30,
            )
            _send(conn, {
                "ok": True,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode,
            })
        except subprocess.TimeoutExpired:
            _send(conn, {"ok": False, "error": "command timed out"})
        except Exception as exc:
            _send(conn, {"ok": False, "error": str(exc)})


# ---------------------------------------------------------------------------
# Client
# ---------------------------------------------------------------------------

def run_client(host: str, port: int, token: str, cmd: str) -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        _send(sock, {"cmd": cmd, "sig": _hmac(token, cmd)})
        resp = _recv(sock)

    if not resp.get("ok"):
        print(f"[error] {resp.get('error', 'unknown error')}", file=sys.stderr)
        return 1

    if resp.get("stdout"):
        print(resp["stdout"], end="")
    if resp.get("stderr"):
        print(resp["stderr"], end="", file=sys.stderr)
    return resp.get("returncode", 0)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Remote control server/client")
    sub = parser.add_subparsers(dest="mode", required=True)

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--host", default=DEFAULT_HOST)
    common.add_argument("--port", type=int, default=DEFAULT_PORT)
    common.add_argument("--token", default="changeme", help="Shared secret token")

    srv = sub.add_parser("server", parents=[common])
    srv  # no extra args needed

    cli = sub.add_parser("client", parents=[common])
    cli.add_argument("--cmd", required=True, help="Shell command to run remotely")

    args = parser.parse_args()

    if args.mode == "server":
        run_server(args.host, args.port, args.token)
    else:
        sys.exit(run_client(args.host, args.port, args.token, args.cmd))


if __name__ == "__main__":
    main()
