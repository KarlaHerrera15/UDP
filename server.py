import socket
import random
import time

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5005

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((SERVER_IP, SERVER_PORT))

# Tiene traccia dei messaggi già ricevuti
received_ids = set()

print(f"Server UDP in ascolto su {SERVER_IP}:{SERVER_PORT}\n")

while True:
    data, client_addr = server_socket.recvfrom(1024)
    message = data.decode('utf-8')

    # Gestione comando di chiusura
    if message.lower() == "exit":
        print("Chiusura server...")
        break

    # Estrarre ID e contenuto del messaggio
    try:
        msg_id, msg_text = message.split(":", 1)
    except ValueError:
        msg_id, msg_text = "?", message

    # Se è la prima volta che arriva questo messaggio, stampalo
    if msg_id not in received_ids:
        print(f"📩 Nuovo messaggio da {client_addr}: {msg_text} (ID={msg_id})")
        received_ids.add(msg_id)
    else:
        print(f"🔁 Messaggio duplicato ricevuto (ID={msg_id}), non ristampo.")

    # Simula perdita pacchetto (30%)
    if random.random() < 0.3:
        print(f"⚠️  Pacchetto (ID={msg_id}) scartato, non invio ACK.\n")
        continue

    # Simula ritardo casuale 0–5s
    delay = random.uniform(0, 5)
    print(f"⏳ Ritardo simulato: {delay:.2f}s per ID={msg_id}")
    time.sleep(delay)

    # Invia ACK con ID
    ack_message = f"ACK:{msg_id}"
    server_socket.sendto(ack_message.encode('utf-8'), client_addr)
    print(f"✅ ACK inviato dopo {delay:.2f}s per ID={msg_id}\n")

server_socket.close()
