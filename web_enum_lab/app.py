from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Welcome to the lab!")

        elif self.path == "/admin":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Nothing here :)")

        elif self.path == "/hidden":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"flag{hidden_directory_found}")

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")

def run():
    server = HTTPServer(("0.0.0.0", 8000), Handler)
    print("Server running on port 8000...")
    server.serve_forever()

if __name__ == "__main__":
    run()
