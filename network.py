import socket

def get_lan_ip() -> str:
    ''' Returns the IP address of the computer in the lan'''
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(('1.1.1.1', 80))
            local_ip, local_port = s.getsockname()
            return local_ip
    except OSError:
        print("[!] Cannot create socket. Returning localhost IP")
        return "127.0.0.1"




