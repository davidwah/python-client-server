# server.py - Simple chat server (broadcast to all clients)
import socket
import threading

HOST = "0.0.0.0"   # Listen on all network interfaces
PORT = 5000        # Chat port (can change if needed)

clients = []       # List of (conn, addr, nickname)

def broadcast(msg, sender_conn=None):
    """Send message to all clients except the sender (if provided)."""
    dead = []
    for conn, _, _ in clients:
        if conn is sender_conn:
            continue
        try:
            conn.sendall(msg)
        except OSError:
            dead.append(conn)
    # clean up disconnected clients
    for d in dead:
        for i, (c, _, _) in enumerate(clients[:]):
            if c is d:
                try:
                    c.close()
                except:
                    pass
                clients.pop(i)
                break

def handle_client(conn, addr):
    try:
        conn.sendall("Masukkan nickname Anda: ".encode("utf-8"))
        nickname = conn.recv(1024).decode("utf-8").strip()
        if not nickname:
            nickname = f"{addr[0]}:{addr[1]}"
        # store client
        clients.append((conn, addr, nickname))
        join_msg = f"🔔 {nickname} bergabung ke chat.\n".encode("utf-8")
        print(join_msg.decode("utf-8").strip())
        broadcast(join_msg, sender_conn=None)

        # main receive loop
        while True:
            data = conn.recv(1024)
            if not data:
                break  # disconnected
            text = data.decode("utf-8").strip()
            if text.lower() in ("/quit", "/exit"):
                break
            out = f"{nickname}: {text}\n".encode("utf-8")
            print(out.decode("utf-8").strip())
            broadcast(out, sender_conn=conn)

    except ConnectionResetError:
        pass
    finally:
        # remove client and announce leave
        for i, (c, a, n) in enumerate(clients[:]):
            if c is conn:
                clients.pop(i)
                leave_msg = f"👋 {n} keluar dari chat.\n".encode("utf-8")
                print(leave_msg.decode("utf-8").strip())
                broadcast(leave_msg, sender_conn=None)
                break
        try:
            conn.close()
        except:
            pass

def main():
    print(f"Server chat berjalan di {HOST}:{PORT}")
    print("Tekan Ctrl+C untuk menghentikan server.")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        while True:
            conn, addr = s.accept()
            # Start a new thread for each client
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")
