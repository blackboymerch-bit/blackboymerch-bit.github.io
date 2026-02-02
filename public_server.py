#!/usr/bin/env python3
"""
Public website server using ngrok tunnel
"""
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pyngrok import ngrok

# Change to the website directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Start HTTP server on port 8000
port = 8000
handler = SimpleHTTPRequestHandler
server = HTTPServer(('localhost', port), handler)

print(f"Starting HTTP server on localhost:{port}...")

# Create ngrok tunnel
try:
    public_url = ngrok.connect(port)
    print(f"\n✅ Your website is now PUBLIC!")
    print(f"🌐 Public URL: {public_url}")
    print(f"📱 Share this link with anyone to access your love story website")
    print(f"\nLocal access: http://localhost:{port}")
    print(f"Press Ctrl+C to stop the server\n")
    
    server.serve_forever()
except Exception as e:
    print(f"Error creating tunnel: {e}")
    print("Make sure you have internet connection")
