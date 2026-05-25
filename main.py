from scapy.all import sniff, IP, TCP, UDP, Raw

IP_PROTOS = {
    1: "ICMP", 2: "IGMP", 6: "TCP", 17: "UDP",
    47: "GRE", 50: "ESP", 51: "AH", 89: "OSPF",
    112: "VRRP"
}

PORT_SERVICES = {
    20: "FTP-DATA", 21: "FTP", 22: "SSH", 23: "TELNET",
    25: "SMTP", 53: "DNS", 67: "DHCP-Server", 68: "DHCP-Client",
    80: "HTTP", 110: "POP3", 123: "NTP", 143: "IMAP",
    443: "HTTPS", 445: "SMB",3389: "RDP"
}

def get_app_protocol(sport, dport):
    if sport in PORT_SERVICES:
        return PORT_SERVICES[sport]
    if dport in PORT_SERVICES:
        return PORT_SERVICES[dport]
    return ""

def process_packet(packet):
    if IP in packet:
        ip_src = packet[IP].src
        ip_dst = packet[IP].dst
        proto_num = packet[IP].proto
        
        proto_name = IP_PROTOS.get(proto_num, f"UNKNOWN({proto_num})")
        app_proto = ""
        
        if TCP in packet:
            app_proto = get_app_protocol(packet[TCP].sport, packet[TCP].dport)
        elif UDP in packet:
            app_proto = get_app_protocol(packet[UDP].sport, packet[UDP].dport)
            
        if app_proto:
            display_proto = f"{proto_name} -> {app_proto}"
        else:
            display_proto = proto_name
            
        print(f"\n[+] {ip_src} --> {ip_dst} | Protocol: {display_proto}")
        
        if Raw in packet:
            try:
                payload = packet[Raw].load.decode('utf-8', errors='ignore').strip()
                if payload:
                    if len(payload) > 100:
                        print(f" Payload: {payload[:100]}... [Truncated]")
                    else:
                        print(f" Payload: {payload}")
            except Exception:
                print(" Payload: [Binary Data]")

if __name__ == "__main__":
    print("Starting the Enhanced Network Sniffer...")
    print("Press Ctrl+C to stop.")
    
    try:
        sniff(prn=process_packet, store=False)
    except PermissionError:
        print("\n[!] Error: You need administrator/root privileges to capture network packets.")