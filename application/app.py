from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import subprocess
import html


class OpsGuardHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"OK")
            return

        fortune = subprocess.check_output(
            ["fortune"], text=True
        )

        cow = subprocess.check_output(
            ["cowsay"], input=fortune, text=True
        )

        body = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>OpsGuard</title>
        </head>
        <body>
            <h1>OpsGuard</h1>
            <p>Secure Kubernetes Deployment</p>
            <pre>{html.escape(cow)}</pre>
        </body>
        </html>
        """.encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


server = ThreadingHTTPServer(
    ("0.0.0.0", 4499), OpsGuardHandler
)

print("OpsGuard running on port 4499", flush=True)
server.serve_forever()
