# Python Chat Application (Client-Server)

Aplikasi chat sederhana berbasis Python yang memungkinkan multiple client berkomunikasi melalui server dalam jaringan lokal (LAN/Wi-Fi). Project ini telah diperbaiki untuk stabilitas dan user experience yang lebih baik.

## ✨ Fitur

### Server Features
- **Multi-client support**: Mendukung multiple client simultan
- **Broadcasting**: Pesan dari satu client diteruskan ke semua client lain  
- **Graceful shutdown**: Server bisa dihentikan dengan aman menggunakan Ctrl+C
- **Connection management**: Otomatis membersihkan client yang disconnect
- **Real-time notifications**: Notifikasi saat client join/leave

### Client Features  
- **Auto-retry connection**: Otomatis mencoba koneksi hingga 3 kali
- **IP validation**: Validasi format IP address sebelum koneksi
- **Connection timeout**: Timeout protection untuk koneksi yang lambat
- **Error handling**: Pesan error yang informatif dan user-friendly
- **Graceful disconnect**: Disconnect yang bersih dengan perintah /quit

## 🔧 Requirements

- **Python**: 3.7 atau lebih baru
- **OS**: Windows, Linux, atau macOS
- **Network**: Semua device harus dalam jaringan yang sama (LAN/Wi-Fi)
- **Modules**: Hanya menggunakan library Python standard (socket, threading, dll)

## 📥 Instalasi

1. **Download/Clone project ini**
   ```bash
   git clone <repository-url>
   cd python-client-server
   ```

2. **Pastikan Python sudah terinstall**
   ```bash
   # Cek versi Python
   python --version
   # atau
   python3 --version
   ```

3. **Tidak ada dependencies tambahan** - project menggunakan library standard Python

## 🚀 Cara Menjalankan

### Step 1: Jalankan Server

1. **Buka terminal/command prompt** di folder project
2. **Jalankan server:**
   ```bash
   # Windows
   python server.py
   
   # Linux/Mac  
   python3 server.py
   ```
3. **Server akan menampilkan:**
   ```
   Server chat berjalan di 0.0.0.0:5000
   Tekan Ctrl+C untuk menghentikan server.
   ```

### Step 2: Cek IP Address Server

Untuk client bisa terhubung, Anda perlu tahu IP address server:

```bash
# Windows
ipconfig

# Linux/Mac
ip a
# atau
ifconfig
```

Cari IP address yang dimulai dengan:
- `192.168.x.x` (jaringan lokal)
- `10.x.x.x` (jaringan private)
- `172.16.x.x` sampai `172.31.x.x` (jaringan private)

### Step 3: Jalankan Client

1. **Di komputer/device lain** (atau komputer yang sama), buka terminal
2. **Jalankan client:**
   ```bash
   # Windows
   python client.py
   
   # Linux/Mac
   python3 client.py
   ```

3. **Masukkan IP server** saat diminta:
   ```
   === Client Chat ===
   Masukkan IP server (contoh: 192.168.1.10, localhost, atau tekan Enter untuk 127.0.0.1): 
   ```
   
   **Options:**
   - Ketik IP server (contoh: `192.168.1.100`)
   - Ketik `localhost` untuk koneksi lokal
   - Tekan **Enter** untuk default `127.0.0.1`

4. **Jika berhasil terhubung:**
   ```
   ✅ Berhasil terhubung ke server!
   Ketik pesan (atau /quit untuk keluar):
   Masukkan nickname Anda: 
   ```

5. **Masukkan nickname** Anda dan mulai chat!

## 💬 Perintah Chat

| Perintah | Fungsi |
|----------|--------|
| `/quit` | Keluar dari chat |
| `/exit` | Keluar dari chat (alias) |
| `Ctrl+C` | Force quit (emergency) |

## 🔧 Troubleshooting

### ❌ Client tidak bisa terhubung

**Kemungkinan penyebab:**
1. **Server tidak berjalan** - Pastikan server.py sudah dijalankan
2. **IP address salah** - Cek ulang IP server dengan `ipconfig`/`ip a`
3. **Firewall blocking** - Disable firewall sementara atau allow port 5000
4. **Beda jaringan** - Pastikan server dan client dalam jaringan yang sama

**Solusi:**
- Client akan otomatis retry 3 kali
- Periksa pesan error yang muncul
- Coba gunakan `localhost` atau `127.0.0.1` jika dalam satu komputer

### ❌ Server tidak bisa dihentikan

**Solusi:** 
- Tekan `Ctrl+C` - server sudah diperbaiki untuk graceful shutdown
- Jika masih hang, tekan `Ctrl+C` beberapa kali atau tutup terminal

### ❌ Pesan tidak muncul di client lain

**Kemungkinan:**
- Client disconnect tanpa notice
- Network issue

**Solusi:**
- Restart client yang bermasalah
- Cek koneksi jaringan

### ❌ Error "Address already in use"

**Solusi:**
- Tunggu 30 detik setelah menutup server
- Atau restart komputer server
- Server sudah menggunakan `SO_REUSEADDR` untuk mengurangi masalah ini

## 🌐 Network Configuration

### Port yang Digunakan
- **Default port**: 5000
- **Protocol**: TCP
- **Interface**: 0.0.0.0 (semua interface)

### Untuk Jaringan Publik/Internet
Project ini dirancang untuk jaringan lokal. Untuk internet:
1. Setup port forwarding di router (port 5000)
2. Gunakan public IP address server
3. **⚠️ Warning**: Tidak ada encryption, jangan untuk data sensitif

## 🔄 Example Session

```
# Terminal 1 (Server)
$ python server.py
Server chat berjalan di 0.0.0.0:5000
Tekan Ctrl+C untuk menghentikan server.
🔔 Alice bergabung ke chat.
Alice: Hello everyone!
🔔 Bob bergabung ke chat.
Bob: Hi Alice!
Alice: How are you Bob?
👋 Alice keluar dari chat.

# Terminal 2 (Client Alice)
$ python client.py
=== Client Chat ===
Masukkan IP server: 192.168.1.100
✅ Berhasil terhubung ke server!
Ketik pesan (atau /quit untuk keluar):
Alice
Masukkan nickname Anda: 🔔 Alice bergabung ke chat.
Hello everyone!
🔔 Bob bergabung ke chat.
Bob: Hi Alice!
How are you Bob?
/quit
Keluar dari chat...

# Terminal 3 (Client Bob)  
$ python client.py
=== Client Chat ===
Masukkan IP server: 192.168.1.100
✅ Berhasil terhubung ke server!
Ketik pesan (atau /quit untuk keluar):
Bob
Masukkan nickname Anda: Alice: Hello everyone!
🔔 Bob bergabung ke chat.
Hi Alice!
Alice: How are you Bob?
👋 Alice keluar dari chat.
```

## 🛠 Technical Details

### Architecture
- **Server**: Multi-threaded TCP server menggunakan `socket` dan `threading`
- **Client**: Single-threaded dengan background thread untuk receiving
- **Protocol**: Plain text over TCP (tidak encrypted)

### Improvements Made
- ✅ Graceful server shutdown dengan signal handling
- ✅ Connection timeout dan retry mechanism  
- ✅ Input validation dan error handling
- ✅ Proper resource cleanup
- ✅ User-friendly error messages
- ✅ Auto-reconnect options

### Security Note
⚠️ **Aplikasi ini untuk pembelajaran dan penggunaan jaringan lokal saja**
- Tidak ada encryption
- Tidak ada authentication  
- Tidak ada input sanitization
- Jangan gunakan untuk data sensitif atau jaringan publik

## 📝 License

Lihat file `LICENSE` untuk detail lisensi.

---

**Selamat mencoba aplikasi chat Python! 🚀**