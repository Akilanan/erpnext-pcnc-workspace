import http.server
import socketserver
import webbrowser
import os
import sys
from pathlib import Path

PORT = 8080
PORTAL_DIR = Path(__file__).parent / "portal"

class PCNCPortalHandler(http.server.SimpleHTTPRequestHandler):
	def __init__(self, *args, **kwargs):
		super().__init__(*args, directory=str(PORTAL_DIR), **kwargs)
		
	def log_message(self, format, *args):
		sys.stdout.write(f"[PCNC Bench Simulator] {self.address_string()} - {format%args}\n")

def run_server():
	os.chdir(PORTAL_DIR)
	with socketserver.TCPServer(("", PORT), PCNCPortalHandler) as httpd:
		print("="*70)
		print(f"🚀 CNC Manufacturing ERPNext Portal running locally at:")
		print(f"   👉 http://localhost:{PORT}")
		print("="*70)
		print("Press Ctrl+C to stop the simulator.")
		try:
			webbrowser.open(f"http://localhost:{PORT}")
		except Exception:
			pass
		try:
			httpd.serve_forever()
		except KeyboardInterrupt:
			print("\n🛑 Shutting down simulator...")

if __name__ == "__main__":
	run_server()
