from scapy.all import *
import threading

# Define rules: You can modify these based on your needs
blocked_ips = ['192.168.1.100']
blocked_ports = [23, 445]  # Example: Block Telnet and SMB ports

# Function to analyze and filter packets
def packet_filter(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        # Check if source or destination IP is blocked
        if src_ip in blocked_ips or dst_ip in blocked_ips:
            print(f"Blocked packet from/to blocked IP: {src_ip} -> {dst_ip}")
            return False  # Drop packet

        # Check for TCP/UDP ports
        if TCP in packet:
            dst_port = packet[TCP].dport
            src_port = packet[TCP].sport
            if dst_port in blocked_ports or src_port in blocked_ports:
                print(f"Blocked packet on blocked port: {src_port} -> {dst_port}")
                return False  # Drop packet

    # If packet passes all rules
    print(f"Allowed packet: {packet.summary()}")
    return True

# Sniff packets in a separate thread
def start_sniffing():
    print("Firewall is running. Press Ctrl+C to stop.")
    sniff(filter="ip", prn=lambda x: x.summary(), store=0, lfilter=packet_filter)

if __name__ == "__main__":
    try:
        # Run sniffing in a thread
        sniff_thread = threading.Thread(target=start_sniffing)
        sniff_thread.start()
    except KeyboardInterrupt:
        print("Firewall stopped.")