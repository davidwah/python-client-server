# client.py - Simple chat client
import socket
import threading
import sys

SERVER_IP = input("Masukkan IP server (contoh 192.168.1.10): ").strip() or "127.0.0.1"
PORT = 5000

def receive_loop(sock):
    """Terima pesan dari server dan tampilkan ke layar."""
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("Koneksi ke server terputus.")
                break
            print(data.decode("utf-8"), end="")
        except OSError:
            break

def main():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            print(f"Menghubungkan ke {SERVER_IP}:{PORT} ...")
            s.connect((SERVER_IP, PORT))

            # Thread untuk menerima pesan
            t = threading.Thread(target=receive_loop, args=(s,), daemon=True)
            t.start()

            # Input nickname (server akan meminta)
            while True:
                msg = input()
                if not msg:
                    continue
                s.sendall((msg + "\n").encode("utf-8"))
                if msg.lower() in ("/quit", "/exit"):
                    print("Keluar...")
                    break

    except ConnectionRefusedError:
        print("Gagal terhubung. Pastikan server berjalan dan IP/port benar.")
    except KeyboardInterrupt:
        print("\nDihentikan oleh pengguna.")
    except Exception as e:
        print("Terjadi error:", e)

if __name__ == "__main__":
    main()
