#!/usr/bin/env bash
# Start Blender with its UI on a virtual X display so the MCP for Blender add-on
# can run its socket server on a headless Linux machine.
# The add-on refuses to start in background mode (blender -b), hence xvfb-run.
#
# Usage: blender_mcp_headless.sh [start|stop|status|restart] [file.blend]
# Env:   BLENDER   path to the Blender executable (default: "blender" on PATH)
#        PORT      add-on socket port (default: 9876)
#        RUN_DIR   where logs and the pid file are kept (default: ./.blender-mcp-run)
set -euo pipefail

BLENDER="${BLENDER:-blender}"
PORT="${PORT:-9876}"
RUN_DIR="${RUN_DIR:-./.blender-mcp-run}"
LOG="$RUN_DIR/blender.log"
PIDFILE="$RUN_DIR/blender.pid"
mkdir -p "$RUN_DIR"

command -v "$BLENDER" >/dev/null 2>&1 || { echo "Blender not found: $BLENDER (set BLENDER=/path/to/blender)" >&2; exit 1; }
command -v xvfb-run >/dev/null 2>&1 || { echo "xvfb-run not found (install xvfb)" >&2; exit 1; }

listening() { (ss -ltn 2>/dev/null || netstat -ltn 2>/dev/null) | grep -q "127.0.0.1:$PORT "; }
running() { [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; }

start() {
  if listening; then echo "Blender MCP add-on already listening on 127.0.0.1:$PORT"; return 0; fi
  nohup xvfb-run -a -s "-screen 0 1280x800x24" "$BLENDER" "$@" >>"$LOG" 2>&1 &
  echo $! > "$PIDFILE"
  for _ in $(seq 1 60); do
    if listening; then echo "Blender MCP add-on listening on 127.0.0.1:$PORT"; return 0; fi
    sleep 1
  done
  echo "Timed out waiting for port $PORT; see $LOG" >&2
  echo "Check that the MCP for Blender add-on is installed and enabled, and auto-start is on." >&2
  return 1
}

stop() {
  if running; then
    pkill -TERM -P "$(cat "$PIDFILE")" 2>/dev/null || true
    kill "$(cat "$PIDFILE")" 2>/dev/null || true
  fi
  rm -f "$PIDFILE"
  echo "stopped"
}

cmd="${1:-start}"; shift || true
case "$cmd" in
  start) start "$@" ;;
  stop) stop ;;
  restart) stop; sleep 2; start "$@" ;;
  status) if listening; then echo "listening on 127.0.0.1:$PORT"; else echo "not running"; exit 1; fi ;;
  *) echo "usage: $0 [start|stop|status|restart] [file.blend]" >&2; exit 2 ;;
esac
