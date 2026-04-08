import socket
import threading
import time

HOST = "127.0.0.1"
PORT = 5000


def connect_to_server():
    """Keep trying to connect until the server becomes available."""
    while True:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        try:
            print(f"Trying to connect to the server at {HOST}:{PORT}...")
            client.connect((HOST, PORT))
            print(f"Connected to the server at {HOST}:{PORT}")
            return client

        except Exception as e:
            print(f"Could not connect to the server: {e}")
            print("Retrying in 2 seconds...")
            time.sleep(2)


def receive_messages(client):
    """Continuously receive messages from the server."""
    while True:
        try:
            message = client.recv(1024)

            if not message:
                print("\nConnection closed by the server.")
                break

            print(f"\n{message.decode('utf-8')}")

        except OSError:
            break

        except Exception as e:
            print(f"\nError while receiving messages: {e}")
            break

    try:
        client.close()
    except Exception:
        pass


def start_client():
    """Start the client, ask for a username, and send messages in a loop."""
    client = connect_to_server()

    print("Type messages. Use 'exit' to leave.")

    try:
        name = input("Enter your name: ").strip()
    except KeyboardInterrupt:
        print("\nClient cancelled before entering a name.")
        try:
            client.close()
        except Exception:
            pass
        return

    if not name:
        name = "Anonymous"

    receiver_thread = threading.Thread(
        target=receive_messages,
        args=(client,),
        daemon=True
    )
    receiver_thread.start()

    while True:
        try:
            text = input("> ")

            if text.lower() == "exit":
                print("Leaving the chat...")
                break

            full_message = f"{name}: {text}"
            client.send(full_message.encode("utf-8"))

        except KeyboardInterrupt:
            print("\nClient closed with Ctrl + C.")
            break

        except Exception as e:
            print(f"\nError while sending message: {e}")
            print("Connection lost. Trying to reconnect...")

            try:
                client.close()
            except Exception:
                pass

            client = connect_to_server()
            print("Reconnected successfully. You can continue sending messages.")

            receiver_thread = threading.Thread(
                target=receive_messages,
                args=(client,),
                daemon=True
            )
            receiver_thread.start()

    try:
        client.close()
    except Exception:
        pass


if __name__ == "__main__":
    start_client()