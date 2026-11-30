import socket

HOST = "127.0.0.1"
PORT = 5060


def calculate(command):
    parts = command.split()

    if len(parts) != 3:
        return "შეცდომა: ფორმატია: ბრძანება რიცხვი რიცხვი"

    op, a_text, b_text = parts

    if op not in ("add", "sub", "mul", "div"):
        return f"შეცდომა: უცნობი ბრძანება {op}"

    try:
        a = float(a_text)
        b = float(b_text)
    except ValueError:
        return "შეცდომა: არგუმენტები რიცხვები უნდა იყოს"

    if op == "add":
        result = a + b
    elif op == "sub":
        result = a - b
    elif op == "mul":
        result = a * b
    else:
        if b == 0:
            return "შეცდომა: ნულზე გაყოფა"
        result = a / b

    return f"{result:g}"


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)
        print("სერვერი ელოდება კლიენტს...")

        conn, addr = server.accept()
        with conn:
            print("დაკავშირდა:", addr)
            while True:
                data = conn.recv(1024)
                if not data:
                    break

                command = data.decode("utf-8").strip()
                print("მივიღეთ:", command)

                if command == "quit":
                    conn.sendall("ნახვამდის".encode("utf-8"))
                    break

                conn.sendall(calculate(command).encode("utf-8"))

    print("სერვერი დასრულდა")


if __name__ == "__main__":
    main()