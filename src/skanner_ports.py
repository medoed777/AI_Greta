import socket


def port_scanner(host, start_port, end_port):
    """Сканер открытых портов"""
    open_ports = []
    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        if result == 0:
            open_ports.append(port)
        sock.close()
    return open_ports


if __name__ == "__main__":
    target_host = input("Введите IP-адрес или хост: ")
    start_port = int(input("Введите начальный порт: "))
    end_port = int(input("Введите конечный порт: "))

    open_ports = port_scanner(target_host, start_port, end_port)
    print(f"Открытые порты на {target_host}: {open_ports}")
