import sys
import datetime
import socket
import textwrap

def scan(host, port, timeout = 0.5):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        if result == 0:
            return 'open'
        elif result == 10060 or result == 11:
            return 'filtered'
        else:
            return 'closed'
    except socket.timeout:
        return 'timeout'
    except socket.error:
        return 'connection error'
    finally:
        sock.close()

def run_scan():
    print('=' * 70)
    print(textwrap.dedent('''
            ███╗   ██╗███████╗ ██████╗     ███████╗ ██████╗ █████╗ ███╗   ██╗███╗   ██╗███████╗██████╗ 
            ████╗  ██║██╔════╝██╔═══██╗    ██╔════╝██╔════╝██╔══██╗████╗  ██║████╗  ██║██╔════╝██╔══██╗
            ██╔██╗ ██║█████╗  ██║   ██║    ███████╗██║     ███████║██╔██╗ ██║██╔██╗ ██║█████╗  ██████╔╝
            ██║╚██╗██║██╔══╝  ██║   ██║    ╚════██║██║     ██╔══██║██║╚██╗██║██║╚██╗██║██╔══╝  ██╔══██╗
            ██║ ╚████║███████╗╚██████╔╝    ███████║╚██████╗██║  ██║██║ ╚████║██║ ╚████║███████╗██║  ██║
            ╚═╝  ╚═══╝╚══════╝ ╚═════╝     ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝
        ''').strip())
    print('=' * 70)
    host = input('enter the domain or ip: ')
    start_port = int(input(f'\nenter start port for {host}: '))
    end_port = int(input(f'\nenter end port for {host}: '))
    start_time = datetime.datetime.now()
    print(f'scanning {host} from {start_port} to {end_port} scan started at {start_time}...')
    open_ports = []

    for port in range(start_port, end_port +1):
        status = scan(host, port)
        print(f'scanning port: {port} status: {status}')
        if status == 'open':
            open_ports.append(port)
            print(f'\nopen port found! {port}\n')
        elif status == 'filtered':
            print(f'filtered port! {port}\n')

    duration = datetime.datetime.now() - start_time
    if open_ports:
        print(f'scan completed! open ports found: {open_ports}. scan duration {duration}')
    else:
        print(f'no open ports found on {host} scan took {duration}')

if __name__ == '__main__':
    try:
        run_scan()
    except KeyboardInterrupt:
        print('exiting scan...')
        sys.exit(1)
    except ValueError:
        print('invalid input.\nexiting now...')
        sys.exit(1)



