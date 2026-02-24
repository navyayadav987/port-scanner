import socket
import argparse 
from concurrent.futures import ThreadPoolExecutor

#------------------------Argument Parser------------------------------
parser = argparse.ArgumentParser(description="Simple Multi-threaded Port Scanner")

parser.add_argument("-t", "--target", required=True, help="Target IP address")
parser.add_argument("-s", "--start", type=int, required=True, help="Start port")
parser.add_argument("-e", "--end", type=int, required=True, help="End port")

args = parser.parse_args()

target = args.target
start_port = args.start
end_port = args.end

open_ports = []

#----------------------- Scan Function ---------------------------
def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    
    result = s.connect_ex((target, port))
    
    if result == 0:
        print(f"Port {port} is OPEN")
        open_ports.append(port)

    s.close()

#----------------------- Main Execution --------------------------------
if __name__ == "__main__":
     # Validate port range 
     if start_port < 1 or end_port > 65535 or start_port > end_port:
          print("Invalid port range.")
          exit()

     print(f"\nScanning {target} from port {start_port} to {end_port}...\n")

# Multi-threaded scanning
with ThreadPoolExecutor(max_workers=100) as executor:
    for port in range(start_port, end_port + 1):
        executor.submit(scan_port, port)

print("\nScan completed!")  

# Save results to file
if open_ports:
    with open("scan_results.txt", "w") as f:
        for port in open_ports:
            f.write(f"Port {port} is OPEN\n")
    print("Results saved to scan_results.txt")
else:
    print("No open ports found.")

