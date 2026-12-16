#!/usr/bin/env python3
"""Minimal client for the MCP for Blender add-on socket server (smoke tests).

Usage:
  python3 blender_mcp_client.py get_scene_info
  python3 blender_mcp_client.py execute_code '{"code": "import bpy; print(len(bpy.data.objects))"}'

Env: BLENDER_HOST (default 127.0.0.1), BLENDER_PORT (default 9876)
"""
import json
import os
import socket
import sys

HOST = os.environ.get("BLENDER_HOST", "127.0.0.1")
PORT = int(os.environ.get("BLENDER_PORT", "9876"))


def send(cmd_type, params=None, timeout=300):
    with socket.create_connection((HOST, PORT), timeout=timeout) as s:
        s.settimeout(timeout)
        s.sendall(json.dumps({"type": cmd_type, "params": params or {}}).encode())
        buf = b""
        while True:
            chunk = s.recv(65536)
            if not chunk:
                break
            buf += chunk
            try:
                return json.loads(buf.decode())
            except json.JSONDecodeError:
                continue
    return json.loads(buf.decode())


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    params = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    try:
        print(json.dumps(send(sys.argv[1], params), indent=1)[:4000])
    except OSError as e:
        print(f"Could not reach Blender MCP at {HOST}:{PORT}: {e}", file=sys.stderr)
        sys.exit(1)
