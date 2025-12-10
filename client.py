# ============= CLIENT.PY =============
import customtkinter as ctk
from datetime import datetime
import threading
import socket
import json

class ChatClient:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Chat Client")
        self.root.geometry("400x550")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.client = None
        self.username = None
        self.connected = False
        
        self.show_connect_screen()
        
    def show_connect_screen(self):
        """Bağlantı ekranını göster"""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.geometry("400x550")
        
        connect_frame = ctk.CTkFrame(self.root)
        connect_frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Başlık
        title_label = ctk.CTkLabel(
            connect_frame, 
            text="💬 Chat Uygulaması",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack(pady=(40, 40))
        
        # Server IP
        ip_label = ctk.CTkLabel(
            connect_frame, 
            text="Server IP Adresi:",
            font=ctk.CTkFont(size=13)
        )
        ip_label.pack(pady=(10, 5))
        
        self.ip_entry = ctk.CTkEntry(
            connect_frame, 
            width=280,
            height=40,
            placeholder_text="Örn: 192.168.1.100",
            font=ctk.CTkFont(size=13)
        )
        self.ip_entry.insert(0, "127.0.0.1")  # Varsayılan localhost
        self.ip_entry.pack(pady=5)
        
        # Port
        port_label = ctk.CTkLabel(
            connect_frame, 
            text="Port:",
            font=ctk.CTkFont(size=13)
        )
        port_label.pack(pady=(20, 5))
        
        self.port_entry = ctk.CTkEntry(
            connect_frame, 
            width=280,
            height=40,
            placeholder_text="5555",
            font=ctk.CTkFont(size=13)
        )
        self.port_entry.insert(0, "5555")
        self.port_entry.pack(pady=5)
        
        # Kullanıcı adı
        username_label = ctk.CTkLabel(
            connect_frame, 
            text="Kullanıcı Adı:",
            font=ctk.CTkFont(size=13)
        )
        username_label.pack(pady=(20, 5))
        
        self.username_entry = ctk.CTkEntry(
            connect_frame, 
            width=280,
            height=40,
            placeholder_text="Adınızı girin",
            font=ctk.CTkFont(size=13)
        )
        self.username_entry.pack(pady=5)
        
        # Hata mesajı
        self.error_label = ctk.CTkLabel(
            connect_frame, 
            text="",
            text_color="red",
            font=ctk.CTkFont(size=12)
        )
        self.error_label.pack(pady=15)
        
        # Bağlan butonu
        connect_btn = ctk.CTkButton(
            connect_frame,
            text="🔌 Bağlan",
            width=280,
            height=45,
            command=self.connect_to_server,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        connect_btn.pack(pady=10)
        
        # Enter ile bağlan
        self.username_entry.bind("<Return>", lambda e: self.connect_to_server())
    
    def connect_to_server(self):
        """Server'a bağlan"""
        ip = self.ip_entry.get().strip()
        port = self.port_entry.get().strip()
        username = self.username_entry.get().strip()
        
        if not ip or not port or not username:
            self.error_label.configure(text="❌ Tüm alanları doldurun!")
            return
        
        if len(username) < 2:
            self.error_label.configure(text="❌ Kullanıcı adı en az 2 karakter olmalı!")
            return
        
        try:
            port = int(port)
            self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client.settimeout(5)
            
            self.error_label.configure(text="⏳ Bağlanıyor...", text_color="yellow")
            self.root.update()
            
            self.client.connect((ip, port))
            self.client.settimeout(None)
            self.client.send(username.encode('utf-8'))
            
            self.username = username
            self.connected = True
            
            # Mesaj alma thread'i
            thread = threading.Thread(target=self.receive_messages)
            thread.daemon = True
            thread.start()
            
            self.show_chat_screen()
            
        except socket.timeout:
            self.error_label.configure(text="❌ Bağlantı zaman aşımı!", text_color="red")
        except ConnectionRefusedError:
            self.error_label.configure(text="❌ Server'a bağlanılamadı!", text_color="red")
        except Exception as e:
            self.error_label.configure(text=f"❌ Hata: {str(e)}", text_color="red")
    
    def receive_messages(self):
        """Server'dan mesaj al"""
        while self.connected:
            try:
                message = self.client.recv(1024).decode('utf-8')
                if message:
                    data = json.loads(message)
                    self.root.after(0, self.handle_message, data)
                else:
                    break
            except:
                if self.connected:
                    self.root.after(0, self.show_disconnect_message)
                break
    
    def show_disconnect_message(self):
        """Bağlantı kopma mesajı"""
        if hasattr(self, 'chat_frame'):
            self.add_system_message("⚠️ Server bağlantısı kesildi!")
    
    def handle_message(self, data):
        """Gelen mesajı işle"""
        if data['type'] == 'message':
            self.add_message(
                data['sender'], 
                data['message'], 
                is_own=(data['sender'] == self.username),
                time=data['time']
            )
        elif data['type'] == 'system':
            self.add_system_message(data['message'])
        elif data['type'] == 'users':
            self.update_user_list(data['users'])
    
    def show_chat_screen(self):
        """Chat ekranını göster"""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.geometry("750x700")
        
        # Ana container
        main_container = ctk.CTkFrame(self.root)
        main_container.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Sol panel (kullanıcı listesi)
        left_panel = ctk.CTkFrame(main_container, width=200)
        left_panel.pack(side="left", fill="y", padx=(0, 10))
        left_panel.pack_propagate(False)
        
        users_title = ctk.CTkLabel(
            left_panel,
            text="👥 Çevrimiçi Kullanıcılar",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        users_title.pack(pady=15)
        
        self.users_frame = ctk.CTkScrollableFrame(left_panel)
        self.users_frame.pack(expand=True, fill="both", padx=8, pady=(0, 10))
        
        # Sağ panel (chat)
        right_panel = ctk.CTkFrame(main_container)
        right_panel.pack(side="right", expand=True, fill="both")
        
        # Üst bar
        top_frame = ctk.CTkFrame(right_panel, height=60)
        top_frame.pack(fill="x", padx=5, pady=5)
        top_frame.pack_propagate(False)
        
        user_label = ctk.CTkLabel(
            top_frame,
            text=f"👤 {self.username}",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        user_label.pack(side="left", padx=20, pady=15)
        
        disconnect_btn = ctk.CTkButton(
            top_frame,
            text="🔌 Bağlantıyı Kes",
            width=140,
            height=35,
            command=self.disconnect,
            fg_color="#d32f2f",
            hover_color="#b71c1c"
        )
        disconnect_btn.pack(side="right", padx=20, pady=15)
        
        # Chat alanı
        self.chat_frame = ctk.CTkScrollableFrame(right_panel)
        self.chat_frame.pack(expand=True, fill="both", padx=5, pady=5)
        
        # Alt bar (mesaj gönderme)
        bottom_frame = ctk.CTkFrame(right_panel, height=100)
        bottom_frame.pack(fill="x", padx=5, pady=5)
        bottom_frame.pack_propagate(False)
        
        self.message_entry = ctk.CTkTextbox(
            bottom_frame,
            height=65,
            wrap="word",
            font=ctk.CTkFont(size=13)
        )
        self.message_entry.pack(side="left", fill="both", expand=True, padx=(10, 5), pady=10)
        
        send_btn = ctk.CTkButton(
            bottom_frame,
            text="📤\nGönder",
            width=100,
            height=65,
            command=self.send_message,
            font=ctk.CTkFont(size=13, weight="bold")
        )
        send_btn.pack(side="right", padx=(5, 10), pady=10)
        
        self.message_entry.bind("<Return>", self.on_enter_press)
        self.message_entry.focus()
        
        self.add_system_message("✅ Sohbete bağlandınız!")
    
    def update_user_list(self, users):
        """Kullanıcı listesini güncelle"""
        for widget in self.users_frame.winfo_children():
            widget.destroy()
        
        for user in users:
            is_current = (user == self.username)
            color = "#1976d2" if is_current else "transparent"
            
            user_frame = ctk.CTkFrame(self.users_frame, fg_color=color)
            user_frame.pack(fill="x", pady=3, padx=5)
            
            prefix = "🔵" if is_current else "🟢"
            suffix = " (Sen)" if is_current else ""
            
            user_label = ctk.CTkLabel(
                user_frame,
                text=f"{prefix} {user}{suffix}",
                anchor="w",
                font=ctk.CTkFont(size=12)
            )
            user_label.pack(padx=10, pady=8, anchor="w")
    
    def on_enter_press(self, event):
        """Enter tuşu ile mesaj gönder"""
        if not event.state & 0x1:  # Shift basılı değilse
            self.send_message()
            return "break"
    
    def send_message(self):
        """Mesaj gönder"""
        message = self.message_entry.get("1.0", "end-1c").strip()
        
        if not message or not self.connected:
            return
        
        try:
            self.client.send(message.encode('utf-8'))
            self.message_entry.delete("1.0", "end")
        except Exception as e:
            self.add_system_message(f"❌ Mesaj gönderilemedi: {e}")
    
    def add_message(self, sender, text, is_own=False, time=None):
        """Chat'e mesaj ekle"""
        msg_frame = ctk.CTkFrame(
            self.chat_frame,
            fg_color=("#1976d2" if is_own else "#2b2b2b"),
            corner_radius=10
        )
        
        if is_own:
            msg_frame.pack(fill="x", padx=(120, 10), pady=5, anchor="e")
        else:
            msg_frame.pack(fill="x", padx=(10, 120), pady=5, anchor="w")
        
        time_str = time or datetime.now().strftime("%H:%M")
        header = ctk.CTkLabel(
            msg_frame,
            text=f"{sender} • {time_str}",
            font=ctk.CTkFont(size=10),
            anchor="w"
        )
        header.pack(anchor="w", padx=12, pady=(8, 2))
        
        message_label = ctk.CTkLabel(
            msg_frame,
            text=text,
            wraplength=340,
            justify="left",
            anchor="w",
            font=ctk.CTkFont(size=13)
        )
        message_label.pack(anchor="w", padx=12, pady=(0, 8))
        
        self.chat_frame._parent_canvas.yview_moveto(1.0)
    
    def add_system_message(self, text):
        """Sistem mesajı ekle"""
        msg_frame = ctk.CTkFrame(
            self.chat_frame,
            fg_color="transparent"
        )
        msg_frame.pack(fill="x", pady=10)
        
        system_label = ctk.CTkLabel(
            msg_frame,
            text=text,
            font=ctk.CTkFont(size=11, slant="italic"),
            text_color="#90caf9"
        )
        system_label.pack()
    
    def disconnect(self):
        """Bağlantıyı kes"""
        self.connected = False
        if self.client:
            try:
                self.client.close()
            except:
                pass
        self.show_connect_screen()
    
    def on_closing(self):
        """Pencere kapatılırken"""
        self.connected = False
        if self.client:
            try:
                self.client.close()
            except:
                pass
        self.root.destroy()
    
    def run(self):
        """Uygulamayı başlat"""
        self.root.mainloop()


if __name__ == "__main__":
    app = ChatClient()
    app.run()