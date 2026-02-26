
from http.server import HTTPServer, SimpleHTTPRequestHandler
import socketserver

PORT = 8080

class MyHTTPRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
    print(f"Server running on port {PORT}")
    print(f"Local access: http://localhost:{PORT}")
    print(f"Network access: http://192.168.0.47:{PORT}")
    httpd.serve_forever()
