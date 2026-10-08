from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        current_hour = datetime.now().hour

        if 10 <= current_hour < 12:
            message = "10-12 | Hello from Mohan"

        elif 16 <= current_hour < 18:
            message = "4-6 | Hello from Pankaj"

        else:
            message = "Website is currently outside the scheduled time."

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        self.wfile.write(message.encode())


server = HTTPServer(("0.0.0.0", 80), Handler)

print("Server running on port 80...")

server.serve_forever()
