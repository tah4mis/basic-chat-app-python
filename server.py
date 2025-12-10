# ============= SERVER.PY =============
import socket
import threading
import json
from datetime import datetime

class ChatServer:
    def __init__(self, host='0.0.0.0', port=5555):
        self.host = host
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.clients = {}  # {socket: username}
        self.running = False
        
    def start(self):
        try:
            self.server.bind((self.host, self.port))
            self.server.listen()
            self.running = True
            print("=" * 50)
            print("🟢 CHAT SERVER BAŞLATILDI")
            print("=" * 50)
            print(f"📡 IP Adresi: {socket.gethostbyname(socket.gethostname())}")
            print(f"🔌 Port: {self.port}")
            print("=" * 50)
            print("✅ Bağlantılar bekleniyor...\n")
            
            while self.running:
                try:
                    client, address = self.server.accept()
                    print(f"📥 Yeni bağlantı: {address[0]}:{address[1]}")
                    thread = threading.Thread(target=self.handle_client, args=(client, address))
                    thread.daemon = True
                    thread.start()
                except Exception as e:
                    if self.running:
                        print(f"❌ Bağlantı hatası: {e}")
                    break
                    
        except Exception as e:
            print(f"❌ Server başlatılamadı: {e}")
            print("💡 Port zaten kullanımda olabilir!")
    
    def handle_client(self, client, address):
        username = None
        try:
            # İlk mesaj username
            username = client.recv(1024).decode('utf-8')
            self.clients[client] = username
            print(f"👤 {username} sohbete katıldı! (Toplam: {len(self.clients)} kullanıcı)")
            
            # Katılma mesajı
            join_msg = json.dumps({
                'type': 'system',
                'message': f'{username} sohbete katıldı!'
            })
            self.broadcast(join_msg, client)
            
            # Aktif kullanıcıları gönder
            users_msg = json.dumps({
                'type': 'users',
                'users': list(self.clients.values())
            })
            self.broadcast(users_msg)
            
            # Mesajları dinle
            while True:
                message = client.recv(1024).decode('utf-8')
                if not message:
                    break
                
                print(f"💬 {username}: {message}")
                
                data = json.dumps({
                    'type': 'message',
                    'sender': username,
                    'message': message,
                    'time': datetime.now().strftime("%H:%M")
                })
                self.broadcast(data, client)
                
        except Exception as e:
            print(f"⚠️ {username or address} bağlantı hatası: {e}")
        finally:
            if client in self.clients:
                username = self.clients[client]
                del self.clients[client]
                print(f"👋 {username} ayrıldı. (Kalan: {len(self.clients)} kullanıcı)")
                
                # Ayrılma mesajı
                leave_msg = json.dumps({
                    'type': 'system',
                    'message': f'{username} ayrıldı.'
                })
                self.broadcast(leave_msg)
                
                # Güncel kullanıcı listesi
                users_msg = json.dumps({
                    'type': 'users',
                    'users': list(self.clients.values())
                })
                self.broadcast(users_msg)
            
            try:
                client.close()
            except:
                pass
    
    def broadcast(self, message, exclude=None):
        """Tüm clientlere mesaj gönder"""
        disconnected = []
        for client in list(self.clients.keys()):
            if client != exclude:
                try:
                    client.send(message.encode('utf-8'))
                except:
                    disconnected.append(client)
        
        # Bağlantısı kopmuş clientleri temizle
        for client in disconnected:
            if client in self.clients:
                del self.clients[client]
    
    def stop(self):
        print("\n🔴 Server kapatılıyor...")
        self.running = False
        for client in list(self.clients.keys()):
            try:
                client.close()
            except:
                pass
        self.server.close()
        print("✅ Server kapatıldı.")


if __name__ == "__main__":
    server = ChatServer()
    try:
        server.start()
    except KeyboardInterrupt:
        server.stop()