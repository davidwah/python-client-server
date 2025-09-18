# client.py - Simple chat client
import socket
import threading
import sys
import ipaddress
import time

PORT = 5000

def validate_ip(ip_str):
    """Validasi format IP address."""
    if not ip_str:
        return False
    try:
        # Coba parse sebagai IP address
        ipaddress.ip_address(ip_str)
        return True
    except ValueError:
        # Cek jika hostname (bukan IP)
        if ip_str.lower() in ['localhost']:
            return True
        # Cek format hostname sederhana
        if all(c.isalnum() or c in '.-' for c in ip_str):
            return True
        return False

def get_server_ip():
    """Meminta input IP server dengan validasi."""
    while True:
        ip = input("Masukkan IP server (contoh: 192.168.1.10, localhost, atau tekan Enter untuk 127.0.0.1): ").strip()
        
        if not ip:  # Default ke localhost
            return "127.0.0.1"
        
        if validate_ip(ip):
            return ip
        else:
            print("Format IP tidak valid. Coba lagi.")

def receive_loop(sock):
    """Terima pesan dari server dan tampilkan ke layar."""
    while True:
        try:
            sock.settimeout(1.0)  # Timeout untuk recv
            data = sock.recv(1024)
            if not data:
                print("\nKoneksi ke server terputus.")
                break
            message = data.decode("utf-8")
            print(message, end="")
        except socket.timeout:
            continue  # Timeout normal, lanjutkan
        except (OSError, ConnectionResetError, ConnectionAbortedError):
            print("\nKoneksi ke server terputus secara tidak terduga.")
            break
        except UnicodeDecodeError:
            print("\nMenerima data yang tidak valid dari server.")
            continue

def connect_to_server(server_ip, max_retries=3):
    """Mencoba koneksi ke server dengan retry mechanism."""
    for attempt in range(max_retries):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(10.0)  # Timeout 10 detik untuk koneksi
            print(f"Mencoba koneksi ke {server_ip}:{PORT} (percobaan {attempt + 1}/{max_retries})...")
            s.connect((server_ip, PORT))
            print("✅ Berhasil terhubung ke server!")
            return s
        except ConnectionRefusedError:
            print(f"❌ Koneksi ditolak. Server mungkin tidak berjalan pada {server_ip}:{PORT}")
        except socket.timeout:
            print(f"❌ Timeout koneksi ke {server_ip}:{PORT}")
        except socket.gaierror as e:
            print(f"❌ Tidak dapat resolve hostname '{server_ip}': {e}")
        except OSError as e:
            print(f"❌ Error jaringan: {e}")
        except Exception as e:
            print(f"❌ Error tidak terduga: {e}")
        
        if s:
            s.close()
        
        if attempt < max_retries - 1:
            print("Mencoba lagi dalam 2 detik...")
            time.sleep(2)
    
    return None

def main():
    print("=== Client Chat ===")
    
    while True:
        # Dapatkan IP server dari user
        server_ip = get_server_ip()
        
        # Coba koneksi ke server
        sock = connect_to_server(server_ip)
        if not sock:
            print(f"\nGagal terhubung ke server {server_ip}:{PORT} setelah beberapa percobaan.")
            retry = input("Coba server lain? (y/n): ").strip().lower()
            if retry != 'y':
                print("Keluar dari program.")
                return
            continue
        
        try:
            # Thread untuk menerima pesan
            receive_thread = threading.Thread(target=receive_loop, args=(sock,), daemon=True)
            receive_thread.start()

            print("Ketik pesan (atau /quit untuk keluar):")
            
            # Loop input pesan
            while True:
                try:
                    msg = input()
                    if not msg.strip():
                        continue
                    
                    sock.sendall(msg.encode("utf-8"))
                    
                    if msg.lower() in ("/quit", "/exit"):
                        print("Keluar dari chat...")
                        break
                        
                except EOFError:
                    print("\nInput terminated.")
                    break
                except KeyboardInterrupt:
                    print("\nDihentikan oleh pengguna.")
                    break
                except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
                    print("\nKoneksi ke server terputus.")
                    break
                except Exception as e:
                    print(f"\nError saat mengirim pesan: {e}")
                    break
            
            break  # Keluar dari loop utama
            
        except KeyboardInterrupt:
            print("\nDihentikan oleh pengguna.")
            break
        except Exception as e:
            print(f"\nTerjadi error: {e}")
            break
        finally:
            if sock:
                try:
                    sock.close()
                except:
                    pass

if __name__ == "__main__":
    main()
