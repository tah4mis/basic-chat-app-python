# 💬 Python Chat Uygulaması

CustomTkinter ile geliştirilmiş modern, gerçek zamanlı mesajlaşma uygulaması. Server-Client mimarisi ile yerel ağ üzerinden çoklu kullanıcı desteği.


##  Özellikler

### Server (server.py)
- Konsol tabanlı, basit arayüz
- Gerçek zamanlı bağlantı ve mesaj logları
- Çoklu kullanıcı desteği (sınırsız)
- Thread-safe işlemler
- Yerel ağ (LAN) desteği
- Düşük kaynak kullanımı

### Client (client.py)
- Modern ve şık CustomTkinter arayüzü
- Gerçek zamanlı mesajlaşma
- Çevrimiçi kullanıcı listesi (sol panel)
- Sistem bildirimleri (katılma/ayrılma)
- Responsive tasarım
- Kendi mesajlarınız sağda, diğerleri solda
- Enter ile gönder, Shift+Enter ile yeni satır
- Kolay bağlantı yönetimi

##  Gereksinimler

- Python 3.7 veya üzeri
- CustomTkinter kütüphanesi

##  Kurulum

1. **Python'un yüklü olduğundan emin olun:**
```bash
python --version
```

2. **CustomTkinter'ı yükleyin:**
```bash
pip install customtkinter
```

3. **Dosyaları indirin:**
- `server.py` - Server dosyası
- `client.py` - Client dosyası

##  Kullanım

###  Server'ı Başlatma

Server'ı çalıştıracağınız bilgisayarda:
```bash
python server.py
```

**Çıktı örneği:**
```
==================================================
CHAT SERVER BAŞTATILDI
==================================================
IP Adresi: 192.168.1.100
Port: 5555
==================================================
Bağlantılar bekleniyor...
```

**Önemli:** IP adresini not alın! Client'lar bu IP'ye bağlanacak.

### Client'ları Başlatma

Her bir kullanıcı için (farklı bilgisayarlarda):
```bash
python client.py
```

**Bağlantı Bilgileri:**
1. **Server IP:** Server'ın gösterdiği IP adresini girin (örn: `192.168.1.100`)
2. **Port:** Varsayılan `5555` (değiştirmediyseniz)
3. **Kullanıcı Adı:** İstediğiniz kullanıcı adını girin (min. 2 karakter)
4. **Bağlan** butonuna tıklayın

### Mesajlaşma

- Mesaj kutusuna yazın
- **Enter** tuşuna basarak gönderin
- **Shift + Enter** ile yeni satır ekleyin
- Sol panelde çevrimiçi kullanıcıları görün


### Server Konsolu
```
==================================================
CHAT SERVER BAŞLATILDI
==================================================
IP Adresi: 192.168.1.100
Port: 5555
==================================================
Bağlantılar bekleniyor...

Yeni bağlantı: 192.168.1.105:54321
Ahmet sohbete katıldı! (Toplam: 1 kullanıcı)
Ahmet: Merhaba herkese!
Mehmet sohbete katıldı! (Toplam: 2 kullanıcı)
Mehmet: Selam!
```

### Client Arayüzü
- **Sol Panel:** Çevrimiçi kullanıcı listesi
- **Orta Alan:** Mesajlaşma ekranı
- **Alt Kısım:** Mesaj yazma alanı ve gönder butonu

## Yapılandırma

### Port Değiştirme

**Server'da:**
```python
# server.py içinde
server = ChatServer(host='0.0.0.0', port=8888)  # Port numarasını değiştirin
```

**Client'ta:**
Bağlantı ekranında Port alanına yeni port numarasını girin.

### IP Adresi

Server varsayılan olarak `0.0.0.0` kullanır (tüm ağ arayüzleri).
Sadece localhost için: `127.0.0.1`

## Sorun Giderme

### "Server'a bağlanılamadı"

**Çözümler:**
1. Server'ın çalıştığından emin olun
2. IP adresini doğru girdiğinizden emin olun
3. Port numarasını kontrol edin
4. Firewall ayarlarını kontrol edin

### Firewall Ayarları

**Windows:**
1. Windows Defender Güvenlik Duvarı'nı açın
2. Gelişmiş Ayarlar → Gelen Kurallar
3. Yeni Kural → Port → TCP → 5555
4. Bağlantıya İzin Ver

**Linux/Mac:**
```bash
# Port 5555'i aç
sudo ufw allow 5555/tcp
```

### "Port zaten kullanımda"

**Çözüm:**
- Başka bir port numarası kullanın (örn: 5556, 8888)
- Veya çalışan programı kapatın:
```bash
# Linux/Mac
lsof -i :5555
kill -9 

# Windows
netstat -ano | findstr :5555
taskkill /PID  /F
```

### IP Adresini Bulma

**Windows:**
```bash
ipconfig
```
`IPv4 Address` satırına bakın.

**Linux/Mac:**
```bash
ifconfig
# veya
ip addr show
```

### Aynı Ağda Değilseniz

Client ve Server'ın **aynı yerel ağda** (WiFi/Ethernet) olması gerekir.
- Farklı ağlardaysanız: Port forwarding veya VPN gerekir
- İnternet üzerinden: Sunucu IP'si public olmalı

## Güvenlik Notları

**Bu uygulama eğitim amaçlıdır:**
- Mesajlar şifrelenmez
- Kimlik doğrulama yoktur
- Üretim ortamında kullanmayın
- Hassas bilgi paylaşmayın

## 📝 Özelleştirme

### Tema Değiştirme
```python
# client.py içinde
ctk.set_appearance_mode("light")  # veya "dark", "system"
ctk.set_default_color_theme("green")  # veya "blue", "dark-blue"
```

### Mesaj Sınırı
```python
# server.py içinde
message = client.recv(2048)  # 1024'ten 2048'e çıkar
```

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.



