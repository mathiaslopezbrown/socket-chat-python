# Socket Chat Python

## 🧠 Description
Socket Chat Python is a real-time terminal chat application built with Python using TCP sockets.

It includes a server capable of handling multiple clients at the same time and broadcasting messages between connected users. The client also supports automatic reconnection if the connection is lost.

---

## ⚙️ Technologies
- Python
- TCP sockets
- Multithreading
- Console / terminal interface

---

## 🚀 How to run

### Start the server

```
python server.py
```

### Start one or more clients

```bash
python client.py
```

The project uses:
- Host: `127.0.0.1`
- Port: `5000`

---

## 🎮 Features
- Real-time messaging through the terminal
- Multiple clients connected at the same time
- Message broadcasting to all connected users
- Custom username input
- Default fallback username (`Anonymous`)
- Automatic client reconnection when the connection is lost
- Server handling of normal and abrupt client disconnections
- Continuous connection retries if the server is unavailable

---

## 🧱 Project Structure

```text
socket_chat_python/
│
├── server.py
├── client.py
└── README.md
```

---

## 🧠 How it works

### Server
The server:
- listens on a TCP socket
- accepts multiple client connections
- creates a new thread for each connected client
- receives incoming messages
- broadcasts messages to the rest of the connected clients
- removes disconnected clients safely

### Client
The client:
- connects to the server
- asks the user for a display name
- sends messages typed in the terminal
- runs a background thread to receive incoming messages
- attempts reconnection automatically if the connection is lost

---

## 📡 Networking Concepts Applied
This project applies:
- client-server architecture
- IP address and port usage
- TCP communication
- socket programming
- multithreading
- broadcasting
- connection retry logic
- disconnection handling
- error handling in network applications

---

## ⚠️ Limitations
- No graphical interface
- No message history persistence
- No private messaging
- Console input and incoming messages can overlap visually in the terminal

---

## 📈 Learnings
During this project I worked on:
- TCP socket communication in Python
- multithreaded client-server systems
- handling multiple simultaneous connections
- broadcasting messages between clients
- managing connection errors and disconnections
- implementing automatic reconnection logic

---

## 🔧 Possible Improvements
- private messages
- chat rooms
- message history storage
- user list display
- timestamps in messages
- improved console formatting
- graceful reconnection with username recovery

---

## 🧩 Challenge Context
This project was developed as part of **Penguin Academy – Batch 5.0**.

- **Stage:** The Huddle
- **Challenge:** Conexion: 0 Ping o muerte

The goal of the challenge was to rebuild basic real-time communication using sockets, client-server architecture, and concurrency.

---

## 👤 Author
Project developed by Mathías López Brown.