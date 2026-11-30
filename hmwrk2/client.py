import socket

HOST = "127.0.0.1"
PORT = 5060

commands = [
    "add 3 4",
    "mul 2.5 4",
    "div 1 0",
    "pow 2 3",
    "add 1",
    "add a b",
    "quit",
]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))

    for command in commands:
        client.sendall(command.encode("utf-8"))
        reply = client.recv(1024).decode("utf-8")
        print(f"{command:<10}→ {reply}")