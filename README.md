# Network Packet Sniffer using Scapy

A simple and enhanced Python-based network packet sniffer built using Scapy.  
This tool captures live network packets, identifies protocols and common services, and displays packet payload data in real time.

---

## Features

- Captures live network traffic
- Detects IP protocols such as:
  - TCP
  - UDP
  - ICMP
  - IGMP
  - GRE
  - OSPF
- Identifies common application-layer services:
  - HTTP
  - HTTPS
  - DNS
  - FTP
  - SSH
  - SMTP
  - SMB
  - RDP
- Displays source and destination IP addresses
- Extracts readable packet payloads
- Truncates long payloads for cleaner output
- Handles binary payloads safely
- Lightweight and easy to use

---

## Technologies Used

- Python 3
- Scapy Library

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/network-packet-sniffer.git
cd network-packet-sniffer
```

### 2. Install Dependencies

```bash
pip install scapy
```

---

## Usage

Run the program with administrator/root privileges.

### Linux / macOS

```bash
sudo python3 main.py
```

### Windows

Run Command Prompt or PowerShell as Administrator:

```bash
python main.py
```

---

## Example Output

```text
Starting the Enhanced Network Sniffer...
Press Ctrl+C to stop.

[+] 192.168.1.5 --> 142.250.183.14 | Protocol: TCP -> HTTPS
 Payload: GET / HTTP/1.1

[+] 192.168.1.5 --> 8.8.8.8 | Protocol: UDP -> DNS
```

---

## How It Works

1. Captures packets using Scapy's `sniff()` function
2. Extracts:
   - Source IP
   - Destination IP
   - Transport protocol
3. Maps protocol numbers to readable names
4. Detects application protocols using common port numbers
5. Displays payload data if available

---

## Project Structure

```text
├── main.py
└── README.md
```

---

## Requirements

- Python 3.x
- Administrator/Root privileges
- Scapy library

---

## Disclaimer

This tool is intended for:
- Educational purposes
- Ethical cybersecurity learning
- Authorized network monitoring only

Do not use this tool on networks without permission.

---

## Future Improvements

- Save captured packets to `.pcap` files
- Add packet filtering options
- GUI dashboard for monitoring
- Real-time traffic statistics
- Export logs to CSV/JSON

---

## Author

Kunal Mistry
