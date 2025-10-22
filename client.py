import socket
import time

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5005

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(2.5)  # timeout per ritrasmissione

NUM_MESSAGES = 10
MAX_RETRIES = 5

print("Client UDP avviato. Invio di 10 messaggi con ACK e ID univoci...\n")

for i in range(1, NUM_MESSAGES + 1):
    msg_id = str(i)
    msg_text = f"{msg_id}:Messaggio {i}"
    attempt = 0
    ack_received = False

    while not ack_received and attempt < MAX_RETRIES:
        attempt += 1
        print(f">> Inviando: {msg_text} (tentativo {attempt})")
        send_time = time.time()
        client_socket.sendto(msg_text.encode('utf-8'), (SERVER_IP, SERVER_PORT))

        try:
            data, _ = client_socket.recvfrom(1024)
            response = data.decode('utf-8')
            rtt = time.time() - send_time

            if response == f"ACK:{msg_id}":
                print(f"   ✅ Ricevuto ACK per Messaggio {i} (RTT: {rtt:.2f}s)\n")
                ack_received = True
            else:
                print(f"   ⚠️ Risposta inattesa: {response}")
        except socket.timeout:
            print("   ⏱️ Timeout — nessun ACK ricevuto, ritrasmissione...\n")

    if not ack_received:
        print(f"❌ Nessun ACK dopo {MAX_RETRIES} tentativi per Messaggio {i}.")
        break

    time.sleep(0.5)

# Chiude connessione
client_socket.sendto("exit".encode('utf-8'), (SERVER_IP, SERVER_PORT))
client_socket.close()
print("Client terminato.")
