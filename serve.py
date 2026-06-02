import os, sys
os.chdir("/Users/clemencechantry/Desktop/PRIMARY DAY LP")
import http.server, socketserver
PORT = int(os.environ.get('PORT', 3456))
Handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()
