# Network Sniffer Using Python

## Project Description
This project is a basic Network Sniffer developed using Python and Scapy. It analyzes network packets and identifies their protocols.

## Technologies Used
- Python
- Scapy
- Npcap

## Features
- Analyzes sample network packets.
- Reads packets from an offline PCAP file.
- Identifies TCP, UDP, and ICMP protocols.
- Displays source and destination IP addresses.
- Generates a packet report.
- Displays a protocol summary.

## Project Files
- `network_sniffer.py` – Main program.
- `create_sample.py` – Creates sample packets.
- `sample.pcap` – Sample packet capture file.
- `packet_report.txt` – Generated analysis report.

## How to Run

1. Install Python.
2. Install Scapy using:

   `python -m pip install scapy`

3. Create the sample PCAP file:

   `python create_sample.py`

4. Run the network sniffer:

   `python network_sniffer.py`

## Output
The program displays packet details and a protocol summary. It also generates `packet_report.txt`.

## Note
This project currently analyzes synthetic sample packets and an offline PCAP file. It does not perform live network capture.

## Conclusion
The project demonstrates basic packet analysis and protocol identification using Python and Scapy.