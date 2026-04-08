import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

clients = []


def broadcast(message, sender=None):
    """Send a message to all connected clients except the sender."""
    disconnected_clients = []

    for client in clients:
        if client != sender:
            try:
                client.send(message)
            except ConnectionResetError:
                print("[DISCONNECTED] A client closed the connection during broadcast.")
                disconnected_clients.append(client)
            except Exception as e:
                print(f"[BROADCAST ERROR] {e}")
                disconnected_clients.append(client)

    for client in disconnected_clients:
        remove_client(client)


def remove_client(client):
    """Remove a client from the active list and close its socket."""
    if client in clients:
        clients.remove(client)

    try:
        client.close()
    except Exception:
        pass


def handle_client(client, address):
    """Receive messages from one client and broadcast them to the others."""
    print(f"[NEW CONNECTION] {address} connected.")

    while True:
        try:
            message = client.recv(1024)

            if not message:
                print(f"[DISCONNECTED] {address} disconnected.")
                remove_client(client)
                break

            text = message.decode("utf-8")
            print(f"[MESSAGE FROM {address}] {text}")

            broadcast(message, sender=client)

        except ConnectionResetError:
            print(f"[DISCONNECTED] {address} closed the connection.")
            remove_client(client)
            break

        except OSError:
            remove_client(client)
            break

        except Exception as e:
            print(f"[ERROR] Problem with {address}: {e}")
            remove_client(client)
            break


def close_server(server):
    """Close all client connections and then close the server socket."""
    print("\n[SERVER STOPPED]")

    for client in clients[:]:
        try:
            client.close()
        except Exception:
            pass

    clients.clear()

    try:
        server.close()
    except Exception:
        pass


def start_server():
    """Start the chat server and accept incoming client connections."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    server.settimeout(1)  # Prevent accept() from blocking forever

    print(f"[SERVER ACTIVE] Listening on {HOST}:{PORT}")

    try:
        while True:
            try:
                client, address = server.accept()
                clients.append(client)

                thread = threading.Thread(
                    target=handle_client,
                    args=(client, address),
                    daemon=True
                )
                thread.start()

                print(f"[ACTIVE CLIENTS] {threading.active_count() - 1}")

            except socket.timeout:
                pass

    except KeyboardInterrupt:
        pass

    finally:
        close_server(server)


if __name__ == "__main__":
    start_server()