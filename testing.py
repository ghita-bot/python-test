import socket

def scan_ports(target):
    print(f"Scanning ports on {target}...")
    for port in range(1, 4000):  # Memindai port dari 1 hingga 1024
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Membuat socket TCP
        result = sock.connect_ex((target, port))  # Mencoba menghubungkan ke port
        if result == 0:  # Jika port terbuka
            print(f"Port {port} is open")
        sock.close()  # Menutup socket

target_ip = input("Enter the target IP address: ")  # Meminta input alamat IP target
scan_ports(target_ip)  # Memanggil fungsi untuk memindai port
