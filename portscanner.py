import socket


def scan(target, ports):
    print("\n Starting Scan For " + str(target))
    for port in range(1, ports):
        scan_port(target, port)


def scan_port(ipaddress, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Without a timeout, filtered/dropped ports hang until the OS gives up,
    # which makes scanning a firewalled host painfully slow.
    s.settimeout(0.5)
    try:
        # connect_ex returns 0 on success instead of raising, so we only
        # swallow the errors we expect (timeouts, refused connections).
        if s.connect_ex((ipaddress, port)) == 0:
            print("[+] Port Opened " + str(port))
    except socket.error:
        pass
    finally:
        s.close()


if __name__ == "__main__":
    targets = input("[*] Enter Targets To Scan(split them by ,): ")
    ports = int(input("[*] Enter How Many Ports You Want To Scan: "))
    if "," in targets:
        print("[*] Scanning Multiple Targets")
        for ip_addr in targets.split(","):
            scan(ip_addr.strip(" "), ports)
    else:
        scan(targets, ports)
