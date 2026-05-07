"""Tests for remote_control.py"""

import sys
import threading
import time
import socket
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from remote_control import run_server, run_client, _hmac, _send, _recv

TOKEN = "test-token-abc"
HOST = "127.0.0.1"


def _find_free_port() -> int:
    with socket.socket() as s:
        s.bind(("", 0))
        return s.getsockname()[1]


def _start_server(port: int) -> threading.Thread:
    t = threading.Thread(target=run_server, args=(HOST, port, TOKEN), daemon=True)
    t.start()
    time.sleep(0.1)  # give the server a moment to bind
    return t


def test_echo_command():
    port = _find_free_port()
    _start_server(port)
    rc = run_client(HOST, port, TOKEN, "echo hello")
    assert rc == 0


def test_returncode_propagated():
    port = _find_free_port()
    _start_server(port)
    rc = run_client(HOST, port, TOKEN, "exit 42")
    assert rc == 42


def test_bad_token_rejected():
    port = _find_free_port()
    _start_server(port)
    rc = run_client(HOST, port, "wrong-token", "echo should-fail")
    assert rc == 1


def test_hmac_deterministic():
    h1 = _hmac(TOKEN, "cmd")
    h2 = _hmac(TOKEN, "cmd")
    assert h1 == h2


def test_hmac_differs_for_different_cmds():
    assert _hmac(TOKEN, "cmd1") != _hmac(TOKEN, "cmd2")
