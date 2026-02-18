import threading
import http.server
import socketserver
import os
from app.bot import run_bot

# Hàm chạy Web Server đơn giản để Render không tắt Bot
def run_health_check_server():
    port = int(os.environ.get("PORT", 8080))
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"Health check server serving at port {port}")
        httpd.serve_forever()

if __name__ == "__main__":
    # Chạy Web Server ở một luồng (thread) riêng
    threading.Thread(target=run_health_check_server, daemon=True).start()
    
    # Chạy Telegram Bot
    run_bot()
