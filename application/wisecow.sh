#!/usr/bin/env bash

# Based on the original Wisecow application.
# Modified for OpsGuard HTTP response handling.

SRVPORT=4499

prerequisites() {
    command -v cowsay >/dev/null 2>&1 &&
    command -v fortune >/dev/null 2>&1 &&
    command -v nc >/dev/null 2>&1 || {
        echo "Install prerequisites."
        exit 1
    }
}

prerequisites

echo "OpsGuard application running on port $SRVPORT..."

while true; do
    BODY="<html><body><pre>$(fortune | cowsay)</pre></body></html>"

    {
        printf 'HTTP/1.1 200 OK\r\n'
        printf 'Content-Type: text/html; charset=utf-8\r\n'
        printf 'Content-Length: %s\r\n' "$(printf '%s' "$BODY" | wc -c)"
        printf 'Connection: close\r\n'
        printf '\r\n'
        printf '%s' "$BODY"
    } | nc -lN "$SRVPORT"

    sleep 0.1
done
