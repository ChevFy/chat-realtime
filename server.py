import socket
import threading

HEADER = 64
server_host = '0.0.0.0'
server_port = 8000
server_address =  (server_host,server_port)

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

server.bind(server_address)

def handle_client(conn , addr):
    print(f"NEW CONNECTION : {addr}")

    connected = True
    while connected :
        msg_length = conn.recv(HEADER).decode().strip()
        if not msg_length:
            break
        
        msg_length = int(msg_length)
        msg = conn.recv(msg_length).decode()

        print(f"[{addr}] : {msg}")
    conn.close()
    print(f"DISCONNECTED: {addr}")

def main():
    server.listen()
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client,args=(conn,addr))
        thread.start()
        print(f"ACTIVE CONNECTION : {threading.active_count() - 1}")

print("SERVER STARTING...")
main()