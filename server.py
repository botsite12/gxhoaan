import http.server
import socketserver
import socket

# Định nghĩa cổng mạng (Port) bạn muốn dùng
PORT = 8080

# Hàm tự động tìm địa chỉ IP mạng LAN (Wi-Fi/LAN) của máy tính bạn
def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Không cần kết nối thật, chỉ mượn route để lấy IP cục bộ
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

# Tạo một trình xử lý HTTP mặc định
Handler = http.server.SimpleHTTPRequestHandler

# Khởi chạy server
try:
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        ip = get_local_ip()
        print("="*50)
        print("🚀 MÁY CHỦ WEB ĐÃ KHỞI CHẠY THÀNH CÔNG!")
        print("="*50)
        print(f"💻 Xem trên máy tính này: http://localhost:{PORT}")
        print(f"📱 Xem trên điện thoại/máy khác: http://{ip}:{PORT}")
        print("="*50)
        print("Nhấn Ctrl + C để tắt máy chủ.")
        
        # Giữ cho server chạy liên tục
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\n🛑 Đã tắt máy chủ web.")
except OSError as e:
    print(f"\n❌ Lỗi: Cổng {PORT} đang bị ứng dụng khác sử dụng. Hãy đổi số PORT trong code thành 8080 nhé.")